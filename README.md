# Luma Genoma Minimax

**Motor de genoma minimax de Ana** — lê sequências de DNA (FASTA), fareja a
qualidade, mede a composição e decide, sob incerteza e sem chutar, qual
conjunto de medidas melhor distingue as sequências. Cada análise sai com
relatório registrado por hash SHA-256.

> Estado: **versão 0.1.0 publicada em 18/12/2026** no repositório
> público `abreutechcontabilidade-web/luma-genoma-mx` e no PyPI
> (`pip install luma-genoma-minimax`, via Trusted Publishing, sem
> token), com licença MIT aprovada pela autora.
> Nome final escolhido pela autora: Luma Genoma Minimax
> (pacote `luma-genoma-minimax`, conferido livre no PyPI em 18/12/2026).

## A essência

```
zbit fareja a qualidade  →  minimax decide sob incerteza  →  registro com hash
(verde/amarelo/vermelho)    (pior caso; empate para e declara)
```

1. **zbit fareja** cada sequência: verde segue, amarelo segue com aviso
   declarado, vermelho (muitos gaps N ou caracteres inválidos) é barrado
   antes de qualquer decisão.
2. **Minimax decide**: entre conjuntos candidatos de features (composição
   GC+entropia, qualidade, conjunto completo), escolhe o que melhor
   discrimina as sequências **no pior caso** — o adversário retira uma
   sequência de cada vez tentando derrubar a discriminação. Features são
   normalizadas antes de comparar. Se der empate ou discriminação zero, o
   motor **para e declara a incerteza** em vez de escolher no escuro.
3. **Registro com hash**: o relatório JSON carrega procedência de cada
   arquivo (nome, bytes, SHA-256) e o SHA-256 do próprio relatório.
   Determinístico: mesma entrada, mesma saída, mesmo hash. Sem ruído
   aleatório na decisão.

Zero dependências: só a biblioteca padrão do Python (≥ 3.9).

## Resultados medidos (18/12/2026)

Rodado sobre **genomas de cloroplasto completos reais**, baixados do NCBI
(banco público, accessions em `dados/accessions.json`, procedência em
`dados/PROCEDENCIA.md`). Relatórios completos em `relatorios/`.

**36 espécies amazônicas/neotropicais** (açaí, buriti, tucumã, mogno, cedro,
jatobá, andiroba, cupuaçu, urucum, mandioca, ingá, graviola, embaúba,
castanheira, seringueira, cacau e outras; qualidade zbit verde nas 36):

- Tamanho do cloroplasto: de **152.646 nt** (canela-sassafrás,
  *Ocotea odorifera*) a **196.038 nt** (graviola, *Annona muricata*).
- GC: de **34,56%** (bálsamo, *Myroxylon balsamum*) a **39,92%** (graviola).
- O minimax escolheu **composição (GC% + entropia)** — a mesma escolha da
  rodada anterior com 3 espécies, agora com 36. Discriminação no pior caso
  0,039096, loss 0,962375. A margem sobre o segundo conjunto é pequena e
  está declarada no relatório.
- Par mais parecido só pelas medidas de composição: **cupuaçu × cacau**
  (distância 0,0170) — os dois são *Theobroma*, parentes do mesmo gênero.
  O motor os colocou lado a lado sem ninguém contar para ele.
- Par mais distinto: **graviola × embaúba** (1,6348).
- 42 espécies buscadas não tinham cloroplasto completo no NCBI nesta busca
  e ficaram fora, listadas no relatório. Ausência no banco não é ausência
  na floresta.
- Determinismo provado: duas rodadas, hash idêntico
  (`b8d03e6691202266a0989445423bb338459e836c0a9be71360fab268362e5859`).

Antes, com 3 espécies (castanheira NC_036412.1, seringueira PV765934.1,
cacau MZ725366.1), a escolha já tinha sido composição, discriminação no
pior caso 0,037438 (`relatorios/RELATORIO.md`).

## Como rodar (um comando)

Depois de publicado, a instalação será `pip install luma-genoma-minimax`.
Enquanto isso, a partir deste repositório:

```bash
pip install .
python scripts/baixar_dados.py          # baixa os 36 FASTA do NCBI
luma-genoma-minimax dados/fasta/*.fasta -o relatorio.json
```

Ou sobre qualquer FASTA seu:

```bash
luma-genoma-minimax especie1.fasta especie2.fasta especie3.fasta
python -m luma_genoma_minimax especie1.fasta especie2.fasta
```

Como biblioteca:

```python
from luma_genoma_minimax import analisar
relatorio = analisar(["a.fasta", "b.fasta", "c.fasta"])
print(relatorio["minimax"]["explicacao"])
print(relatorio["sha256_relatorio"])
```

Testes (13 do motor + 2 do pacote, sem rede):

```bash
python -m unittest discover -s testes
```

## Conjectura registrada (18/12/2026)

Previsão **pré-registrada, não descoberta**: tamboril
(*Enterolobium contortisiliquum*) e *Albizia niopoides*, ainda sem
plastoma completo no NCBI, terão, quando sequenciadas, região repetida
invertida (IR) expandida de **38–42 kb por cópia**, plastoma total de
**173–179 kb** e SSC menor que **7 kb**. Enunciado, evidência medida,
literatura conferida, o que derrubaria a conjectura e teste proposto em
[`CONJECTURA.md`](CONJECTURA.md); dados em
`relatorios/relatorio-conjectura.json` (SHA-256
`1d8c3ce3f420966026b3cf74858d748a680efcc61ad927fa21028e725c97de1f`),
código em `scripts/conjectura.py`.

## Limites declarados

- Isto **não é descoberta biológica**. GC, entropia, gaps e ORF simples
  descrevem a sequência; não provam função, adaptação nem parentesco fino.
- **Cloroplasto não é o genoma nuclear** — é a parte herdada pela mãe,
  muito usada para comparar espécies de planta, e é só ela que foi medida.
- **Distância por features não é filogenia**: não substitui alinhamento
  nem árvore evolutiva. O par cupuaçu×cacau é um sinal de composição,
  não uma prova de parentesco.
- ORF simples é aproximação na fita direta, sem modelo de gene.
- A amostra é enviesada para espécies que alguém já sequenciou e depositou
  no NCBI.
- O minimax escolhe o conjunto de medidas que melhor distingue **estas**
  sequências no pior caso; não valida hipótese biológica.

## Autoria e origem

Invenção de **Ana**: juntar minimax (decisão sob incerteza fora de jogos),
genoma (FASTA) e o zbit farejando qualidade, com parada declarada quando a
incerteza vence. O motor original dela (`omega_minimax_fasta.py`,
MinimaxBioEngine) vivia no repositório dela e testava com FASTA sintético.
Em 18/12/2026 o motor foi aperfeiçoado com Muse (determinismo sem ruído
aleatório, features normalizadas, adversário de pior caso explícito,
empate parando e declarando) e medido sobre dados reais do NCBI.
Detalhes e hashes em `REGISTRO-DE-AUTORIA.md` e `CHANGELOG.md`.

Licença: **MIT**, aprovada pela autora em 18/12/2026 (ver `LICENSE`).
Publicado no GitHub em 18/12/2026.

---

## English summary

**Luma Genoma Minimax** is Ana's genome minimax engine: it reads DNA
sequences (FASTA), sniffs sequence quality with her zbit traffic-light
(green/yellow/red; red is blocked), measures composition features (GC%,
Shannon entropy, N gaps, simple ORFs), and uses a deterministic minimax —
worst case over leave-one-out removal, features normalized, ties stop and
declare uncertainty instead of guessing — to choose which feature set best
discriminates the sequences. Every run emits a JSON report with per-file
provenance and a SHA-256 hash; same input, same output, same hash.
Zero dependencies (Python ≥ 3.9 standard library only).

Measured on 2026-12-18 over **36 real Amazonian/Neotropical chloroplast
genomes** from NCBI (accessions in `dados/accessions.json`): sizes
152,646–196,038 nt, GC 34.56–39.92%, minimax chose composition
(GC + entropy) with worst-case discrimination 0.039096; closest pair by
composition alone was cupuaçu × cacao (both *Theobroma*). Honest limits:
this is not a biological discovery, chloroplast is not the nuclear genome,
and feature distance is not phylogeny. Version 0.1.0 prepared 2026-12-18,
not yet published; MIT license proposed, pending the author's approval.
