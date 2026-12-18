# Relatório do selo da conjectura — features finas nas 36 espécies

Data: 18/12/2026. Código: `scripts/conjectura.py` (determinístico, sem rede). Dados: `relatorios/relatorio-conjectura.json`, SHA-256 `1d8c3ce3f420966026b3cf74858d748a680efcc61ad927fa21028e725c97de1f`, idêntico em duas rodadas. Testes: `testes/test_conjectura.py`, 2 verdes.

Features finas medidas: IR estimada por k-mers canônicos duplicados (k=31), desvio de k-mers 3/4, homopolímeros, SSR dinucleotídeo, GC por janela de 1 kb, skews GC/AT, razões observada/esperada de dinucleotídeos.

Achados e destino de cada um:
- IR estimada: outlier extremo na graviola (z robusto 35), grupo Ingeae ~40 kb, Lauraceae ~20 kb. Virou a conjectura (ver ../CONJECTURA.md), com literatura conferida.
- Correlações fortes: GC × desvio-padrão do GC por janela r = −0,977; IR × tamanho r = 0,969; k-mer3 × k-mer4 r = 0,950. Esperadas por construção/composição, declaradas, não viraram conjectura.
- Skew GC/AT com sinal invertido em 6 espécies: artefato provável de orientação de depósito. Descartado com declaração.
- Banana e embaúba com menor desvio de k-mers (z ≈ −3): registrado, sem força para conjectura sozinho.
