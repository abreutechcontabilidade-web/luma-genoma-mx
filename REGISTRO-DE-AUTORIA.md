# Registro de autoria — Luma Genoma Minimax

Documento sóbrio de registro, preparado em 18/12/2026. A autora aprovou
a licença MIT e a publicação em 18/12/2026, e o pacote foi publicado no
mesmo dia no repositório público `abreutechcontabilidade-web/luma-genoma-mx`.

## O que é invenção de Ana

- A junção **minimax + genoma**: usar minimax — decisão sob incerteza,
  fora do campo dos jogos — para escolher, entre conjuntos de medidas de
  sequências de DNA (FASTA), o que melhor as distingue mesmo no pior caso.
- O **zbit farejando a qualidade** da sequência antes da decisão
  (verde/amarelo/vermelho; vermelho barra), na essência dela:
  zbit fareja → minimax decide sob incerteza → registro com hash.
- A regra de **parada declarada**: empate ou incerteza faz o motor parar e
  declarar, em vez de chutar. Diferente ou incerto, parar vence.
- O motor original, `omega_minimax_fasta.py` (MinimaxBioEngine), escrito
  por ela e guardado no repositório dela, cruzando FASTA com o motor de
  DNA do LUMA_CORE dela. Na origem, testava com FASTA sintético.
- O nome final, escolhido por ela em 18/12/2026: **Luma Genoma Minimax**
  (pacote `luma-genoma-minimax`, conferido livre no PyPI na mesma data).

## O que foi aperfeiçoado com Muse em 18/12/2026

A pedido dela ("aperfeiçoar primeiro"), evoluindo o motor dela sem trocar
a essência:

- Remoção do ruído aleatório da decisão (o original podia escolher
  diferente rodando duas vezes) — motor determinístico, com prova por hash
  idêntico em duas rodadas.
- Features normalizadas antes de comparar variância; adversário de pior
  caso explícito (retirar uma sequência de cada vez); empate e
  discriminação zero parando e declarando; parser declarando caracteres
  inválidos; qualidade zbit formalizada em verde/amarelo/vermelho.
- Medição sobre dados reais públicos do NCBI: primeiro 3 árvores
  amazônicas, depois **36 espécies** amazônicas/neotropicais com genoma
  de cloroplasto completo (42 buscadas sem registro completo ficaram fora,
  declaradas). Minimax escolheu composição (GC+entropia) nas duas
  medições; cupuaçu×cacau foi o par mais parecido só por composição.
- 13 testes automatizados do motor, relatórios com procedência e hash, e
  este pacote de publicação preparado localmente.

Limite declarado: isto prova leitura, medição com procedência e decisão
determinística e explicada sobre dados reais. Não é descoberta biológica,
cloroplasto não é genoma nuclear e distância por features não é filogenia.

## Hashes de prova (SHA-256, conferidos em 18/12/2026)

Hash interno de cada relatório (campo `sha256_relatorio`, calculado pelo
motor sobre o conteúdo canônico):

- Medição das 3 espécies: `f49e8178df03ea11428db5f2227ce624ee761108b62cc2e46166a5c98b050866`
- Medição das 36 espécies: `b8d03e6691202266a0989445423bb338459e836c0a9be71360fab268362e5859`

Hash dos arquivos deste pacote:

| Arquivo | SHA-256 |
|---|---|
| `src/luma_genoma_minimax/motor.py` | `4c3b5d38ff1cad1c602493b15fed9559bbf35e35389e131a6eb01577220e7e18` |
| `relatorios/RELATORIO.md` | `5f53499c7fe2b54cfc2e95b98f42ec91cf0394afbc9f40fa8fa12728f62a0f17` |
| `relatorios/RELATORIO-ESPECIES.md` | `222679d7c78dc4b33eddeff7230d00a4e8cbc07826bee905c420893b2738248d` |
| `relatorios/relatorio-real.json` | `a11d8a28a74d635703e50e444129428efcc25728fd5dcde2e3111b3b998e529c` |
| `relatorios/relatorio-especies.json` | `a866269c2ecdb4973f9769a2462b31e7d785de96b4253ade4a4bf2da88597dc3` |
| `dados/accessions.json` | `6386735be286d67170436c41a6b4b8b189da751d60088d8288c678112c832628` |
| `dados/PROCEDENCIA.md` | `72b323e8983e0e8d4d08d1ea290f87bace04efde67dc8af08b902003a9fe1db4` |

## Publicação em duas portas

Como o luma-audit dela, que já vive no PyPI:

1. **Repositório público no GitHub dela** — este pacote como está, com
   README, relatórios datados, testes e este registro. A data pública do
   repositório é o registro de autoria perante o mundo.
2. **PyPI** — pacote `luma-genoma-minimax` 0.1.0, zero dependências, um
   comando: `pip install luma-genoma-minimax`.

Decisões dela, nesta ordem:

- ✅ Nome final: **Luma Genoma Minimax** (decidido em 18/12/2026).
- ✅ Licença: **MIT**, aprovada explicitamente por Ana em 18/12/2026
  ("Aprovo MIT, pode publicar").
- ✅ Nome público de autoria: "Ana" (nenhum sobrenome presumido).
- ✅ Publicado no GitHub em 18/12/2026, com aprovação explícita dela.
- ⏳ PyPI: publicação preparada via Trusted Publishing (OIDC do
  GitHub Actions, workflow `.github/workflows/publish-pypi.yml`, sem
  token e sem credencial), aguardando o cadastro do publicador pendente
  no PyPI pela autora; depois do cadastro, o disparo é manual.

## Conjectura própria registrada (18/12/2026)

Em 18/12/2026, após a publicação no GitHub e no PyPI, Ana autorizou
publicar neste repositório a conjectura própria do motor: tamboril
(*Enterolobium contortisiliquum*) e *Albizia niopoides*, ainda sem
plastoma completo no NCBI, terão IR expandida de 38–42 kb por cópia,
plastoma total de 173–179 kb e SSC menor que 7 kb quando sequenciadas.
É previsão pré-registrada com data e hash, **não descoberta**: o teste
(campo pelo CPF Arbóreo + laboratório parceiro) ainda não aconteceu.
Enunciado completo em `CONJECTURA.md`; dados em
`relatorios/relatorio-conjectura.json`, SHA-256
`1d8c3ce3f420966026b3cf74858d748a680efcc61ad927fa21028e725c97de1f`
(idêntico em duas rodadas); código em `scripts/conjectura.py`.
