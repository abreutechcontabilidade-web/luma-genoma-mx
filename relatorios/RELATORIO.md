# Relatório — Motor de Genoma Minimax sobre dados reais

Data: 18/12/2026. Dados: genomas de cloroplasto completos de três árvores
amazônicas, baixados do NCBI (ver `dados/PROCEDENCIA.md`). Relatório completo
em `relatorio-real.json`, SHA-256
`f49e8178df03ea11428db5f2227ce624ee761108b62cc2e46166a5c98b050866`.

## O que o motor mediu

| Árvore | Accession | Tamanho | GC | Entropia | Gaps N | ORFs simples | Qualidade (zbit) |
|---|---|---|---|---|---|---|---|
| Castanheira (*Bertholletia excelsa*) | NC_036412.1 | 160.472 nt | 36,43% | 1,9460 | 0% | 378 | verde |
| Seringueira (*Hevea brasiliensis*) | PV765934.1 | 161.334 nt | 35,71% | 1,9403 | 0% | 350 | verde |
| Cacau (*Theobroma cacao*) | MZ725366.1 | 160.589 nt | 36,89% | 1,9496 | 0% | 371 | verde |

## O que o minimax escolheu, e por quê

Escolheu **A_Composicao (GC% + entropia)**. As features foram normalizadas
antes de comparar (no motor antigo, a contagem de ORF, por ser número grande,
esmagava o GC%). O adversário do minimax retira uma sequência de cada vez,
tentando derrubar a discriminação; mesmo nesse pior caso, composição
discriminou 0,0374, acima de qualidade (gaps+entropia, quase zero porque não
há gaps) e do conjunto completo. Loss 0,9639. Sem ruído aleatório: rodar de
novo dá exatamente o mesmo resultado e o mesmo hash.

Em linguagem simples: as três árvores são parecidas no cloroplasto, e o que
mais separa uma da outra, com segurança, é a composição de letras (GC e
entropia), não a qualidade nem a contagem bruta de ORFs.

## Limites honestos

- Isto **prova** que o motor lê genoma real público, mede com procedência e
  decide de forma determinística e explicada.
- Isto **não é descoberta biológica**: GC/entropia/ORF simples descrevem a
  sequência, não provam função, adaptação nem parentesco fino.
- Cloroplasto não é o genoma nuclear; ORF simples é aproximação na fita
  direta, sem modelo de gene.
- Três sequências é amostra pequena; o próximo selo natural é rodar em
  dezenas de espécies amazônicas e comparar com literatura.
