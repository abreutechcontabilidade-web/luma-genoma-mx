# Relatório — Motor de Genoma Minimax: dezenas de espécies amazônicas

Data: 18/12/2026. **36 espécies** com genoma de cloroplasto completo público no NCBI, baixadas e medidas (procedência em `dados/PROCEDENCIA.md`). Relatório completo em `relatorio-especies.json`, SHA-256 `b8d03e6691202266a0989445423bb338459e836c0a9be71360fab268362e5859`. Rodado duas vezes: hash idêntico, determinismo provado.

## Tabela resumida

| Espécie | Nome comum | Accession | Tamanho (nt) | GC % | Entropia | Qualidade zbit |
|---|---|---|---:|---:|---:|---|
| *Amburana cearensis* | cumaru-de-cheiro | NC_067514.1 | 161.700 | 35.45 | 1.9378 | verde |
| *Ananas comosus* | abacaxi | NC_026220.1 | 159.636 | 37.37 | 1.9534 | verde |
| *Annona muricata* | graviola | NC_052008.1 | 196.038 | 39.92 | 1.9704 | verde |
| *Astrocaryum aculeatum* | tucumã | NC_044482.1 | 156.804 | 37.43 | 1.9538 | verde |
| *Bertholletia excelsa* | castanheira | NC_036412.1 | 160.472 | 36.43 | 1.9460 | verde |
| *Bixa orellana* | urucum | NC_041550.1 | 159.708 | 36.42 | 1.9460 | verde |
| *Bowdichia virgilioides* | sucupira | MW628962.1 | 163.078 | 35.89 | 1.9417 | verde |
| *Carapa guianensis* | andiroba | NC_037442.1 | 159.483 | 37.91 | 1.9572 | verde |
| *Carica papaya* | mamão | NC_010323.1 | 160.100 | 36.89 | 1.9497 | verde |
| *Cecropia pachystachya* | embaúba | NC_039763.1 | 153.925 | 36.55 | 1.9470 | verde |
| *Cedrela odorata* | cedro | NC_037251.1 | 158.558 | 37.88 | 1.9570 | verde |
| *Cedrelinga cateniformis* | cedrorana | PQ868097.1 | 176.700 | 35.33 | 1.9369 | verde |
| *Centrolobium robustum* | araribá | PV870824.1 | 158.844 | 36.20 | 1.9442 | verde |
| *Chrysophyllum cainito* | caimito | NC_053850.1 | 158.841 | 36.80 | 1.9489 | verde |
| *Coffea arabica* | café | PV021911.1 | 155.189 | 37.43 | 1.9538 | verde |
| *Dalbergia nigra* | jacarandá-da-bahia | NC_058537.1 | 155.330 | 36.05 | 1.9431 | verde |
| *Euterpe oleracea* | açaí | NC_057603.1 | 158.802 | 37.34 | 1.9531 | verde |
| *Hevea brasiliensis* | seringueira | NC_015308.1 | 161.191 | 35.74 | 1.9405 | verde |
| *Hymenaea courbaril* | jatobá | NC_066083.1 | 160.147 | 35.80 | 1.9408 | verde |
| *Inga edulis* | ingá | NC_047315.1 | 175.674 | 35.48 | 1.9382 | verde |
| *Mangifera indica* | manga | NC_035239.1 | 157.780 | 37.89 | 1.9571 | verde |
| *Manihot esculenta* | mandioca | PX309532.1 | 161.561 | 35.87 | 1.9415 | verde |
| *Mauritia flexuosa* | buriti | NC_029947.1 | 156.367 | 37.45 | 1.9540 | verde |
| *Musa acuminata* | banana | NC_065468.1 | 170.299 | 36.82 | 1.9492 | verde |
| *Myracrodruon urundeuva* | aroeira | NC_058755.1 | 159.883 | 37.85 | 1.9569 | verde |
| *Myroxylon balsamum* | bálsamo | MW628963.1 | 179.362 | 34.56 | 1.9300 | verde |
| *Ochroma pyramidale* | balsa | NC_084136.1 | 161.375 | 36.78 | 1.9487 | verde |
| *Ocotea odorifera* | canela-sassafrás | NC_061546.1 | 152.646 | 39.18 | 1.9658 | verde |
| *Parkia pendula* | visgueiro | QB095431.1 | 161.458 | 35.99 | 1.9425 | verde |
| *Persea americana* | abacate | NC_031189.1 | 152.723 | 39.10 | 1.9653 | verde |
| *Pouteria caimito* | abiu | NC_052730.1 | 158.916 | 36.83 | 1.9492 | verde |
| *Samanea saman* | bordão-de-velho | NC_034992.1 | 176.717 | 35.26 | 1.9363 | verde |
| *Stryphnodendron adstringens* | barbatimão | NC_044627.1 | 162.169 | 35.94 | 1.9420 | verde |
| *Swietenia macrophylla* | mogno | MH348156.1 | 159.276 | 37.95 | 1.9575 | verde |
| *Theobroma cacao* | cacau | NC_014676.2 | 160.619 | 36.87 | 1.9495 | verde |
| *Theobroma grandiflorum* | cupuaçu | QB228299.1 | 160.871 | 36.83 | 1.9491 | verde |

## Extremos medidos

- Maior GC: *Annona muricata* (graviola, NC_052008.1) — 39.9157%
- Menor GC: *Myroxylon balsamum* (bálsamo, MW628963.1) — 34.5569%
- Maior genoma de cloroplasto: *Annona muricata* (graviola, NC_052008.1) — 196.038 nt
- Menor genoma de cloroplasto: *Ocotea odorifera* (canela-sassafrás, NC_061546.1) — 152.646 nt
- Maior entropia: *Annona muricata* (graviola, NC_052008.1) — 1.970394
- Menor entropia: *Myroxylon balsamum* (bálsamo, MW628963.1) — 1.929974

## Decisão minimax com dezenas

Escolheu de novo **A_Composicao (GC% + entropia)** — a mesma escolha das 3 espécies, agora com 36. Discriminação no pior caso (adversário retira uma sequência) 0,039096, loss 0,962375. Ficou perto de B_Qualidade (pior caso 0,038877), porque a entropia sozinha já separa bem; C_Completo ficou atrás (0,036412). Ou seja: com dezenas, a conclusão se manteve, mas a margem sobre o segundo lugar é pequena e declarada.

## Mais parecidas e mais distintas (por features medidas)

Distância euclidiana sobre features normalizadas (GC, entropia, tamanho, ORFs simples). É aproximação por composição, **não é filogenia**.

Mais parecidas:
- *Theobroma grandiflorum* × *Theobroma cacao* — distância 0.0170
- *Cedrela odorata* × *Carapa guianensis* — distância 0.0230
- *Parkia pendula* × *Stryphnodendron adstringens* — distância 0.0277
- *Cedrelinga cateniformis* × *Samanea saman* — distância 0.0295
- *Stryphnodendron adstringens* × *Bowdichia virgilioides* — distância 0.0326

Mais distintas:
- *Hymenaea courbaril* × *Annona muricata* — distância 1.5639
- *Annona muricata* × *Myroxylon balsamum* — distância 1.5937
- *Annona muricata* × *Amburana cearensis* — distância 1.6005
- *Annona muricata* × *Hevea brasiliensis* — distância 1.6276
- *Annona muricata* × *Cecropia pachystachya* — distância 1.6348

O par mais parecido é cupuaçu × cacau, os dois *Theobroma* — o motor, só por composição, colocou parentes do mesmo gênero lado a lado. A graviola (*Annona muricata*) é a mais distinta do conjunto: maior genoma e maior GC medidos.

## Não encontradas com cloroplasto completo no NCBI nesta busca

*Attalea speciosa*, *Handroanthus impetiginosus*, *Dipteryx odorata*, *Copaifera langsdorffii*, *Virola surinamensis*, *Ceiba pentandra*, *Paullinia cupana*, *Dinizia excelsa*, *Manilkara huberi*, *Aniba rosaeodora*, *Mezilaurus itauba*, *Brosimum guianense*, *Ficus insipida*, *Jacaranda copaia*, *Apuleia leiocarpa*, *Astronium graveolens*, *Enterolobium contortisiliquum*, *Albizia niopoides*, *Lecythis pisonis*, *Eschweilera ovata*, *Nectandra megapotamica*, *Licaria canella*, *Clarisia racemosa*, *Pourouma cecropiifolia*, *Tabebuia aurea*, *Bagassa guianensis*, *Dimorphandra mollis*, *Swartzia langsdorffii*, *Ormosia arborea*, *Andira fraxinifolia*, *Platymiscium floribundum*, *Pterocarpus rohrii*, *Tachigali vulgaris*, *Vouacapoua americana*, *Rollinia mucosa*, *Duguetia lanceolata*, *Xylopia aromatica*, *Mora paraensis*, *Macrolobium bifolium*, *Hymenolobium petraeum*, *Vatairea macrocarpa*, *Machaerium scleroxylon*.

## Limites honestos

- Prova leitura, medição com procedência e decisão determinística em escala de dezenas; não é descoberta biológica nem prova de parentesco, função ou adaptação.
- Cloroplasto não é genoma nuclear; ORF simples é aproximação; distância por features não substitui filogenia por alinhamento.
- Amostra enviesada para espécies que alguém já sequenciou e depositou; ausência no NCBI não significa ausência na floresta.
- Nome comum é referência popular segura nos casos listados; o que manda é o nome científico e o accession.
