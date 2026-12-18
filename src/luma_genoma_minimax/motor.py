# -*- coding: utf-8 -*-
"""Motor de Genoma Minimax — evolução do MinimaxBioEngine de Ana.

Essência preservada: zbit fareja (qualidade verde/amarelo/vermelho) →
minimax decide sob incerteza (pior caso, sem chute) → registro com hash.

Correções sobre o original (omega_minimax_fasta.py):
- sem ruído aleatório na loss (determinístico: mesma entrada, mesma saída);
- features normalizadas (min-max) antes de comparar variância, para
  contagem de ORF não esmagar GC% só por ter escala maior;
- adversário explícito: pior caso retirando uma sequência (leave-one-out);
- empate ou discriminação zero faz PARAR e declarar, não escolher no escuro;
- parser declara caracteres inválidos em vez de engoli-los em silêncio.
"""
import argparse
import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

BASES_VALIDAS = set("ACGTUNRYSWKMBDHV")  # IUPAC
EPSILON_EMPATE = 1e-9

SUBCONJUNTOS = {
    "A_Composicao": ["gc_pct", "entropia"],
    "B_Qualidade": ["gaps_n_pct", "entropia"],
    "C_Completo": ["gc_pct", "entropia", "gaps_n_pct", "orf_simples"],
}


def parse_fasta(texto):
    """Parser FASTA robusto: multilinha, minúsculas, inválidos declarados."""
    registros = []
    atual = None
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha:
            continue
        if linha.startswith(">"):
            cabecalho = linha[1:].strip()
            partes = cabecalho.split(None, 1)
            atual = {
                "id": partes[0] if partes else "",
                "descricao": partes[1] if len(partes) > 1 else "",
                "sequencia_bruta": "",
            }
            registros.append(atual)
        elif atual is not None:
            atual["sequencia_bruta"] += linha.replace(" ", "").upper()
    for r in registros:
        bruta = r.pop("sequencia_bruta").replace("U", "T")
        invalidos = Counter(c for c in bruta if c not in BASES_VALIDAS)
        r["sequencia"] = "".join(c for c in bruta if c in BASES_VALIDAS)
        r["caracteres_invalidos"] = dict(sorted(invalidos.items()))
        r["total_invalidos"] = sum(invalidos.values())
    return registros


def entropia_shannon(seq):
    """Entropia (bits) sobre A/C/G/T apenas; N e ambiguidades fora da conta."""
    bases = [c for c in seq if c in "ACGT"]
    if not bases:
        return 0.0
    contagem = Counter(bases)
    n = len(bases)
    return -sum((c / n) * math.log2(c / n) for c in contagem.values())


def contar_orfs_simples(seq, minimo_nt=90):
    """ORFs simples: ATG até stop (TAA/TAG/TGA) no mesmo quadro, 3 quadros,
    só fita direta. Aproximação declarada, não é predição de gene."""
    stops = {"TAA", "TAG", "TGA"}
    total = 0
    for quadro in range(3):
        i = quadro
        while i + 3 <= len(seq):
            if seq[i:i + 3] == "ATG":
                j = i + 3
                achou = False
                while j + 3 <= len(seq):
                    if seq[j:j + 3] in stops:
                        if j + 3 - i >= minimo_nt:
                            total += 1
                        achou = True
                        break
                    j += 3
                i = (j + 3) if achou else (i + 3)
            else:
                i += 3
    return total


def extrair_features(registro):
    seq = registro["sequencia"]
    comprimento = len(seq)
    acgt = sum(1 for c in seq if c in "ACGT")
    gc = sum(1 for c in seq if c in "GC")
    ns = seq.count("N")
    ambiguas = sum(1 for c in seq if c in "RYSWKMBDHV")
    return {
        "id": registro["id"],
        "descricao": registro["descricao"],
        "comprimento": comprimento,
        "gc_pct": round(100.0 * gc / acgt, 4) if acgt else 0.0,
        "entropia": round(entropia_shannon(seq), 6),
        "gaps_n_pct": round(100.0 * ns / comprimento, 4) if comprimento else 0.0,
        "ambiguas_pct": round(100.0 * ambiguas / comprimento, 4) if comprimento else 0.0,
        "atg_count": seq.count("ATG"),
        "orf_simples": contar_orfs_simples(seq),
        "caracteres_invalidos": registro["caracteres_invalidos"],
        "total_invalidos": registro["total_invalidos"],
    }


def farejar_qualidade(f):
    """zbit fareja: verde segue, amarelo segue com aviso, vermelho barra."""
    if f["comprimento"] == 0:
        return "vermelho", "sequência vazia"
    pct_invalidos = 100.0 * f["total_invalidos"] / max(1, f["comprimento"] + f["total_invalidos"])
    if pct_invalidos > 1.0 or f["gaps_n_pct"] > 10.0:
        return "vermelho", f"inválidos {pct_invalidos:.2f}% ou gaps N {f['gaps_n_pct']:.2f}% acima do limite"
    if pct_invalidos > 0 or f["gaps_n_pct"] > 1.0 or f["ambiguas_pct"] > 1.0:
        return "amarelo", "há inválidos/gaps/ambiguidades em nível baixo; segue declarado"
    return "verde", "sem inválidos, gaps e ambiguidades dentro do limite"


def _normalizar(features, chaves):
    """Min-max por feature entre as sequências; faixa zero vira tudo zero."""
    norm = {f["id"]: {} for f in features}
    for k in chaves:
        valores = [float(f[k]) for f in features]
        lo, hi = min(valores), max(valores)
        for f, v in zip(features, valores):
            norm[f["id"]][k] = 0.0 if hi == lo else (v - lo) / (hi - lo)
    return norm


def _variancia(valores):
    if len(valores) < 2:
        return 0.0
    media = sum(valores) / len(valores)
    return sum((v - media) ** 2 for v in valores) / len(valores)


def _discriminacao(norm, ids, chaves):
    if len(ids) < 2:
        return 0.0
    return sum(_variancia([norm[i][k] for i in ids]) for k in chaves) / len(chaves)


def minimax(features):
    """Minimax determinístico: maximiza a discriminação no PIOR caso
    (adversário retira a sequência que mais ajuda). Empate/zero = parar."""
    ids = [f["id"] for f in features]
    if len(ids) < 2:
        return {"decisao": "parar", "escolha": None,
                "explicacao": "Menos de 2 sequências: sem comparação, minimax para e declara incerteza."}
    todas = sorted({k for ks in SUBCONJUNTOS.values() for k in ks})
    norm = _normalizar(features, todas)
    resultados = []
    for nome, chaves in SUBCONJUNTOS.items():
        completa = _discriminacao(norm, ids, chaves)
        pior = min(
            (_discriminacao(norm, [i for i in ids if i != fora], chaves) for fora in ids),
            default=0.0,
        ) if len(ids) > 2 else completa
        resultados.append({
            "subconjunto": nome, "features": chaves,
            "discriminacao_completa": round(completa, 6),
            "discriminacao_pior_caso": round(pior, 6),
            "loss": round(1.0 / (1.0 + pior), 6),
        })
    ordenados = sorted(resultados, key=lambda r: r["loss"])
    melhor, segundo = ordenados[0], ordenados[1]
    if melhor["discriminacao_pior_caso"] <= 0:
        return {"decisao": "parar", "escolha": None, "resultados": resultados,
                "explicacao": "Discriminação zero no pior caso: as sequências não se distinguem por estas features; minimax para e declara, sem chutar."}
    if abs(melhor["loss"] - segundo["loss"]) <= EPSILON_EMPATE:
        return {"decisao": "parar", "escolha": None, "resultados": resultados,
                "explicacao": f"Empate entre {melhor['subconjunto']} e {segundo['subconjunto']} (loss {melhor['loss']}): incerteza declarada, sem chute."}
    return {
        "decisao": "escolher", "escolha": melhor["subconjunto"],
        "features_escolhidas": melhor["features"], "resultados": resultados,
        "explicacao": (f"Minimax escolheu {melhor['subconjunto']} {melhor['features']}: "
                       f"mesmo no pior caso (retirando uma sequência) discrimina "
                       f"{melhor['discriminacao_pior_caso']}, acima dos demais; loss {melhor['loss']}."),
    }


def analisar(arquivos):
    """arquivos: lista de Path FASTA. Retorna relatório com hash."""
    features, procedencia = [], []
    for caminho in arquivos:
        dados = Path(caminho).read_bytes()
        procedencia.append({
            "arquivo": Path(caminho).name,
            "sha256_arquivo": hashlib.sha256(dados).hexdigest(),
            "bytes": len(dados),
        })
        for registro in parse_fasta(dados.decode("utf-8", errors="replace")):
            f = extrair_features(registro)
            cor, motivo = farejar_qualidade(f)
            f["qualidade_zbit"] = cor
            f["qualidade_motivo"] = motivo
            f["arquivo_origem"] = Path(caminho).name
            features.append(f)
    utilizaveis = [f for f in features if f["qualidade_zbit"] != "vermelho"]
    relatorio = {
        "motor": "Motor de Genoma Minimax (evolução do MinimaxBioEngine de Ana)",
        "essencia": "zbit fareja -> minimax decide sob incerteza -> registro com hash",
        "procedencia_arquivos": procedencia,
        "sequencias": features,
        "minimax": minimax(utilizaveis),
        "limites": [
            "Features de composição (GC, entropia, gaps, ORF simples) descrevem a sequência; não provam função biológica nem descoberta.",
            "ORF simples é aproximação na fita direta, sem modelo de gene.",
            "Minimax escolhe o subconjunto de features que melhor distingue ESTAS sequências no pior caso; não valida hipótese biológica.",
        ],
    }
    canonico = json.dumps(relatorio, ensure_ascii=False, sort_keys=True).encode("utf-8")
    relatorio["sha256_relatorio"] = hashlib.sha256(canonico).hexdigest()
    return relatorio


def main(argv=None):
    p = argparse.ArgumentParser(description="Motor de Genoma Minimax de Ana")
    p.add_argument("fasta", nargs="+", help="arquivos FASTA")
    p.add_argument("-o", "--saida", help="gravar relatório JSON neste caminho")
    args = p.parse_args(argv)
    relatorio = analisar(args.fasta)
    texto = json.dumps(relatorio, ensure_ascii=False, indent=2)
    if args.saida:
        Path(args.saida).write_text(texto + "\n", encoding="utf-8")
    for f in relatorio["sequencias"]:
        print(f"{f['id']}: {f['comprimento']} nt, GC {f['gc_pct']}%, "
              f"entropia {f['entropia']}, gaps N {f['gaps_n_pct']}%, "
              f"ORFs simples {f['orf_simples']}, qualidade {f['qualidade_zbit']}")
    print(relatorio["minimax"]["explicacao"])
    print(f"SHA-256 do relatório: {relatorio['sha256_relatorio']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
