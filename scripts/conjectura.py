#!/usr/bin/env python3
"""Selo da conjectura própria — features finas determinísticas nas 36 espécies.
Sem rede, sem aleatoriedade. Saída: relatorio-conjectura.json + hash."""
import json, math, hashlib, re, statistics
from collections import Counter
from pathlib import Path

BASE = Path(__file__).parent.parent  # raiz do repositório
# 36 accessions do conjunto (2 alternativos fora: MZ725366.1 cacau, PV765934.1 seringueira)
FORA = {"MZ725366.1", "PV765934.1"}

def ler_fasta(p):
    nome, seq = "", []
    for linha in p.read_text().splitlines():
        if linha.startswith(">"):
            nome = linha[1:]
        else:
            seq.append(linha.strip().upper())
    return nome, "".join(seq)

def features(seq):
    n = len(seq)
    c = Counter(seq)
    gc = (c["G"] + c["C"]) / n
    # skews
    gc_skew = (c["G"] - c["C"]) / max(1, c["G"] + c["C"])
    at_skew = (c["A"] - c["T"]) / max(1, c["A"] + c["T"])
    # k-mers 3 e 4: distância de assinatura (desvio da expectativa por composição)
    def kmer_dev(k):
        km = Counter(seq[i:i+k] for i in range(n - k + 1))
        tot = sum(km.values())
        esp = {}
        for mer in km:
            p = 1.0
            for b in mer:
                p *= c[b] / n
            esp[mer] = p
        return sum(abs(km[m]/tot - esp[m]) for m in km) / 2
    # homopolímeros >=8 e >=12, maior corrida
    corridas = [len(m.group(0)) for m in re.finditer(r"A+|T+|G+|C+", seq)]
    homo8 = sum(1 for x in corridas if x >= 8) / n * 1e5
    homo12 = sum(1 for x in corridas if x >= 12)
    maior_corrida = max(corridas)
    # SSR dinucleotídeo >=6 repetições (12 nt)
    ssr_di = len(re.findall(r"((?:AT|TA|AG|GA|CT|TC|AC|CA|GT|TG|CG|GC){6,})", seq)) / n * 1e5
    # GC por janela 1000: variância e extremos
    janelas = [ (s.count("G")+s.count("C"))/len(s) for s in (seq[i:i+1000] for i in range(0, n-999, 1000)) ]
    gc_janela_sd = statistics.pstdev(janelas) if janelas else 0.0
    gc_janela_max = max(janelas) if janelas else gc; gc_janela_min = min(janelas) if janelas else gc
    # dinucleotídeos específicos (razões observada/esperada)
    di = Counter(seq[i:i+2] for i in range(n-1))
    def oe(d):
        return (di[d]/(n-1)) / ((c[d[0]]/n)*(c[d[1]]/n))
    # IR estimada: k-mers canônicos (fita/reverso-complemento) duplicados, k=31
    comp = str.maketrans("ACGT", "TGCA")
    km = Counter()
    for i in range(n - 30):
        m = seq[i:i+31]; r = m.translate(comp)[::-1]
        km[min(m, r)] += 1
    ir_est = sum(v - 1 for v in km.values() if v > 1)
    return {
        "ir_estimada": ir_est,
        "tamanho": n, "gc": round(gc,6), "gc_skew": round(gc_skew,6), "at_skew": round(at_skew,6),
        "kmer3_dev": round(kmer_dev(3),6), "kmer4_dev": round(kmer_dev(4),6),
        "homo8_por100k": round(homo8,3), "homo12": homo12, "maior_corrida": maior_corrida,
        "ssr_di_por100k": round(ssr_di,3),
        "gc_janela_sd": round(gc_janela_sd,6), "gc_janela_max": round(gc_janela_max,4),
        "gc_janela_min": round(gc_janela_min,4),
        "oe_CG": round(oe("CG"),4), "oe_TA": round(oe("TA"),4), "oe_AA": round(oe("AA"),4),
        "oe_AT": round(oe("AT"),4),
    }

def main():
    especies = {}
    for p in sorted((BASE/"dados"/"fasta").glob("*.fasta")):
        acc = p.stem
        if acc in FORA:
            continue
        nome, seq = ler_fasta(p)
        especies[acc] = {"cabecalho": nome, **features(seq)}
    assert len(especies) == 36, len(especies)
    feats = [k for k in next(iter(especies.values())) if k != "cabecalho"]
    # outliers robustos mediana/MAD (z modificado)
    outliers = {}
    for f in feats:
        vals = [e[f] for e in especies.values()]
        med = statistics.median(vals)
        mad = statistics.median([abs(v-med) for v in vals]) or 1e-12
        zs = {acc: round(0.6745*(e[f]-med)/mad, 2) for acc, e in especies.items()}
        top = sorted(zs.items(), key=lambda kv: -abs(kv[1]))[:3]
        outliers[f] = {"mediana": med, "top": top}
    # correlações de Pearson entre features
    def pearson(xs, ys):
        mx, my = statistics.mean(xs), statistics.mean(ys)
        num = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
        den = math.sqrt(sum((x-mx)**2 for x in xs) * sum((y-my)**2 for y in ys))
        return num/den if den else 0.0
    corrs = []
    for i, a in enumerate(feats):
        for b in feats[i+1:]:
            r = pearson([e[a] for e in especies.values()], [e[b] for e in especies.values()])
            corrs.append((round(r,3), a, b))
    corrs.sort(key=lambda t: -abs(t[0]))
    rel = {"data": "2026-12-18", "n_especies": 36, "especies": especies,
           "outliers": outliers, "correlacoes_top": corrs[:15]}
    texto = json.dumps(rel, ensure_ascii=False, sort_keys=True, indent=1)
    (BASE/"relatorios"/"relatorio-conjectura.json").write_text(texto)
    print("SHA256", hashlib.sha256(texto.encode()).hexdigest())
    for f in feats:
        print(f, outliers[f]["top"])
    print("CORR", corrs[:10])

if __name__ == "__main__":
    main()
