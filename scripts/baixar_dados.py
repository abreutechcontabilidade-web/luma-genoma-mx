# -*- coding: utf-8 -*-
"""Baixa os FASTA de cloroplasto do NCBI pelos accessions registrados.

Os FASTA grandes não vão embutidos no pacote. Este script baixa cada
accession de dados/accessions.json via E-utilities (efetch), respeitando o
limite do NCBI sem chave (até 3 requisições/segundo; aqui, 1 a cada 0,4 s),
pula o que já existe e confere o SHA-256 quando registrado.

Uso:
    python scripts/baixar_dados.py                 # conjunto das 36 espécies
    python scripts/baixar_dados.py --todos         # inclui os 2 alternativos
    python scripts/baixar_dados.py --destino dados/fasta
"""
import argparse
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
PAUSA_S = 0.4  # rate limit NCBI sem chave: máx. 3 req/s


def baixar(accession):
    params = urllib.parse.urlencode({
        "db": "nuccore", "id": accession, "rettype": "fasta",
        "retmode": "text", "tool": "luma-genoma-minimax",
    })
    req = urllib.request.Request(f"{EFETCH}?{params}",
                                 headers={"User-Agent": "luma-genoma-minimax/0.1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def main(argv=None):
    p = argparse.ArgumentParser(description="Baixa FASTA do NCBI (accessions registrados)")
    p.add_argument("--destino", default=str(RAIZ / "dados" / "fasta"))
    p.add_argument("--todos", action="store_true",
                   help="inclui os 2 accessions alternativos do selo das 3 espécies")
    p.add_argument("--forcar", action="store_true", help="rebaixa mesmo se já existir")
    args = p.parse_args(argv)

    lista = json.loads((RAIZ / "dados" / "accessions.json").read_text(encoding="utf-8"))
    registros = [r for r in lista["registros"]
                 if args.todos or r["conjunto"] == "36_especies"]
    destino = Path(args.destino)
    destino.mkdir(parents=True, exist_ok=True)

    baixados = pulados = divergentes = falhas = 0
    for i, r in enumerate(registros):
        caminho = destino / r["arquivo"]
        if caminho.exists() and not args.forcar:
            pulados += 1
            continue
        if i:
            time.sleep(PAUSA_S)
        try:
            dados = baixar(r["accession"])
        except Exception as e:  # rede/NCBI: declara e segue, sem inventar dado
            print(f"FALHA {r['accession']} ({r['especie']}): {e}")
            falhas += 1
            continue
        if not dados.startswith(b">"):
            print(f"FALHA {r['accession']}: resposta não é FASTA, não gravado")
            falhas += 1
            continue
        caminho.write_bytes(dados)
        baixados += 1
        esperado = r.get("sha256_arquivo")
        if esperado:
            obtido = hashlib.sha256(dados).hexdigest()
            if obtido != esperado:
                divergentes += 1
                print(f"AVISO {r['accession']}: SHA-256 difere do registrado em "
                      f"18/12/2026 (registro pode ter sido atualizado no NCBI)")
        print(f"ok {r['accession']} {r['especie']} ({len(dados)} bytes)")

    print(f"\nBaixados: {baixados} | já existiam: {pulados} | "
          f"hash divergente: {divergentes} | falhas: {falhas}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
