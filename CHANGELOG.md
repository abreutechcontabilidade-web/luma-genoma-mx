# Changelog — Luma Genoma Minimax

Linha do tempo honesta. Datas só onde há prova; o que não tem data
registrada está declarado como sem data, sem inventar.

## [0.1.0] — 18/12/2026

Licença MIT aprovada explicitamente pela autora em 18/12/2026 e pacote
publicado no GitHub na mesma data. PyPI é o passo seguinte.

### Origem (antes de 18/12/2026, no repositório de Ana)

- `omega_minimax_fasta.py` — o MinimaxBioEngine de Ana: lia FASTA, extraía
  GC/entropia/gaps/ORF e usava minimax para escolher o subconjunto de
  features mais discriminativo, cruzando com o motor de DNA do LUMA_CORE
  dela. Testava com FASTA sintético.
- Defeitos do original, achados na leitura do código: ruído aleatório na
  loss (rodar duas vezes podia escolher diferente) e variância comparada
  sem normalização (contagem de ORF esmagava GC% pela escala).

### 18/12/2026 — aperfeiçoamento e medições reais

- Motor evoluído sem perder a essência (zbit fareja qualidade → minimax
  decide sob incerteza → registro com hash): determinístico, features
  normalizadas min-max, adversário explícito de pior caso (leave-one-out),
  empate/discriminação zero para e declara, parser declara caracteres
  inválidos, qualidade zbit verde/amarelo/vermelho barrando o vermelho.
- Primeira medição real: 3 árvores amazônicas com cloroplasto completo do
  NCBI (castanheira NC_036412.1, seringueira PV765934.1, cacau
  MZ725366.1). Minimax escolheu composição (GC+entropia), pior caso
  0,037438. Relatório em `relatorios/RELATORIO.md`.
- Segunda medição: **36 espécies** amazônicas/neotropicais com cloroplasto
  completo real do NCBI (42 buscadas sem registro completo ficaram fora,
  declaradas). Minimax escolheu composição de novo, pior caso 0,039096;
  cupuaçu×cacau o par mais parecido só por composição; graviola o extremo
  de GC (39,92%) e tamanho (196.038 nt). Relatório em
  `relatorios/RELATORIO-ESPECIES.md`.
- 13 testes do motor verdes; hash idêntico em duas rodadas nas duas
  medições (determinismo provado).
- Nome final escolhido pela autora em 18/12/2026: **Luma Genoma Minimax**
  (pacote `luma-genoma-minimax`, conferido livre no PyPI na mesma data).
- Pacote de publicação preparado localmente: `pyproject.toml` zero
  dependências, CLI de um comando, script de download dos dados do NCBI
  (FASTA não embutidos), relatórios como prova datada, registro de
  autoria. Licença MIT aprovada pela autora e publicação no GitHub em
  18/12/2026; PyPI em seguida, com chave no cofre.
