# Conjectura própria — Luma Genoma Minimax

**Data:** 18/12/2026 · **Autoria:** Ana, com Muse · **Estado:** conjectura registrada e publicada neste repositório em 18/12/2026, com aprovação de Ana. NÃO é descoberta: é previsão pré-registrada, aguardando teste.
**Hash dos dados:** `relatorios/relatorio-conjectura.json` SHA-256 `1d8c3ce3f420966026b3cf74858d748a680efcc61ad927fa21028e725c97de1f` (duas rodadas, hash idêntico).

## Enunciado testável (uma frase)

Espécies amazônicas da tribo Ingeae ainda sem plastoma completo no NCBI — em especial *Enterolobium contortisiliquum* e *Albizia niopoides*, da nossa lista de 42 não encontradas — terão, quando sequenciadas, região repetida invertida (IR) expandida de 38–42 kb por cópia, plastoma total de 173–179 kb e região de cópia única pequena (SSC) reduzida a menos de 7 kb.

## Evidência medida (36 espécies reais, NCBI)

Estimador nosso, sem anotação: k-mers canônicos de 31 nt (fita e reverso-complemento) duplicados contam o tamanho de uma cópia da IR. Mediana das 36: 26,5 kb. Os extremos:

| Espécie | Accession | IR estimada | Plastoma |
|---|---|---:|---:|
| graviola *Annona muricata* | NC_052008.1 | 59,8 kb | 196.038 |
| bálsamo *Myroxylon balsamum* | MW628963.1 | 41,1 kb | 179.362 |
| ingá *Inga edulis* | NC_047315.1 | 40,4 kb | 175.674 |
| bordão-de-velho *Samanea saman* | NC_034992.1 | 40,0 kb | 176.717 |
| cedrorana *Cedrelinga cateniformis* | PQ868097.1 | 39,7 kb | 176.700 |
| banana *Musa acuminata* | NC_065468.1 | 36,0 kb | 170.299 |
| canela-sassafrás *Ocotea odorifera* | NC_061546.1 | 20,1 kb | 152.646 |
| abacate *Persea americana* | NC_031189.1 | 20,0 kb | 152.723 |

Correlação IR estimada × tamanho total: r = 0,969. As três Ingeae medidas (ingá, bordão-de-velho, cedrorana) caem juntas em 39,7–40,4 kb, longe da mediana e das outras leguminosas do conjunto (~26 kb: jatobá, sucupira, visgueiro, barbatimão, jacarandá, araribá, cumaru-de-cheiro).

Calibração do estimador contra anotação publicada: graviola 59,8 kb estimados vs 58.797 bp anotados (+1,7%); cedrorana 39,7 vs 39.828 bp (−0,3%); abacate 20,0 vs 20.052 bp por cópia (−0,2%).

## O que a literatura já sabe (não é novidade nossa)

- Expansão de IR em *Annona*/Annonaceae: conhecida desde 2020 (graviola IR 58.797 bp, SSC 3.105 bp) e mapeada em 28 espécies da família (IR 25,9–64,6 kb).
- Expansão de IR em leguminosas mimosoides/Ingeae: conhecida desde 2015 (*Inga*, *Acacia*, deslocamento de fronteira IR–SSC de ~13 kb) e confirmada em 2025 na cedrorana (IR 39.828 bp, SSC 5.010 bp).
- Contração de IR em Lauraceae (abacate, canela-sassafrás ~20 kb): conhecida, ligada a perdas de fragmentos na IR.
- Bálsamo com IR expandida e maior plastoma entre leguminosas investigadas: já descrito em preprint de 2021.

O que é nosso: a previsão quantitativa registrada com data para espécies ainda não sequenciadas, e o estimador simples calibrado que a sustenta.

## O que derrubaria a conjectura

Sequenciar o plastoma completo de *Enterolobium contortisiliquum* ou *Albizia niopoides* e encontrar IR fora de 38–42 kb, ou SSC acima de 7 kb, ou plastoma fora de 173–179 kb. Um só desses fora da faixa, com montagem conferida, derruba o enunciado como está.

## Teste proposto (laboratório + campo)

1. Campo (CPF Arbóreo): coletar folha de indivíduo identificado e georreferenciado das duas espécies, com foto e guardião, como já fazemos com árvore registrada; secar em sílica, voucher depositado.
2. Laboratório parceiro (universidade/ONG): extração de DNA, sequenciamento de leitura curta ou longa, montagem do plastoma, anotação das fronteiras IR/SSC.
3. Controles: rodar o mesmo estimador em ingá (positivo, ~40 kb) e jatobá (negativo, ~26 kb) na mesma bancada; conferir montagem por cobertura nas fronteiras.
4. Critério pré-registrado: faixa acima, sem ajustar depois de ver o resultado.

## Limites

- Estimador por k-mer conta duplicação exata de 31 nt; IR com divergência entre cópias subestima; repetições fora da IR superestimam um pouco (graviola +1,7%).
- Amostra de 36 enviesada para o já sequenciado; três Ingeae é base pequena, por isso a faixa é larga.
- Skew de GC/AT mostrou sinal invertido em 6 espécies: provavelmente orientação de depósito da sequência, artefato, não biologia — descartado como achado.
- Conjectura não prova função, adaptação nem parentesco; só estrutura prevista.
