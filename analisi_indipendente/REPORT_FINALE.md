# System One contro piccoli LLM per la scelta dei tool a bordo del ROSbot XL

Rapporto finale dell'analisi indipendente, 30/11/2026. Dati: tutti i run fino al 27/11/2026.

Questo documento riunisce in un solo testo `REPORT.md` (dati fino al 25/11), `REVISIONE.md` (autocritica, analisi
aggiuntive, piano) e `REPORT_T1.md` (test T1-A+ e T1-B). Dove i tre dicono cose diverse vale questo; le differenze sono
elencate nel §7. I dettagli, le tabelle complete e i controlli restano nei tre documenti e nelle uscite di `out/`, che
qui sono citate per nome. Tutto si rifà con `run_all.sh` (§8).

**Ambito:** solo l'approccio On-CPS, cioè tutto sulla scheda del robot (Jetson Orin, 8 GB condivisi tra CPU e GPU), con
la ZED accesa. L'Off-CPS resta fuori.

---

## 1. Risultati principali

| # | risultato | forza |
| --- | --- | --- |
| 1 | **Scelta singola: stessa accuratezza, System One 5,6 volte più veloce.** 89,4% contro 90,9% (permutazione tra modelli p = 0,76); tempo di decisione 1,19 s contro 6,71 s (p = 0,029). Il GLMM con MCMC non trova differenze tra backend (coefficiente S1 −0,07 logit, HDI [−2,23, +2,03]) | solido |
| 2 | **System One da 3-4B al limite della memoria con la ZED accesa.** Nel T1-B d1:3b non si è mai caricato (168 richieste fallite su 168), tev1:4b solo dopo che la ZED si è fermata. A ottobre funzionavano, con meno di 0,6 GB liberi. I System One piccoli (tev1:0.8b, d1-omni) girano con la ZED accesa | solido (come fatto); causa da verificare |
| 3 | **Multi-step: gli LLM pianificano meglio, i System One costano 6,6 volte meno tempo.** Piano giusto 68,3% contro 25,9% (p = 0,012), primo passo 85,5% contro 53,6% (p = 0,006). Il miglior System One (d1:3b, 50%) vale gli LLM più deboli; il GLMM è più prudente (HDI che tocca lo zero) | solido nella direzione, con sovrapposizione |
| 4 | **Il nome del tool conta per gli LLM sulle richieste di percezione.** Nello stesso run, con controlli: differenza nelle differenze +17 punti [8, 28]; GLMM +1,19 logit [0,32, 2,15]. È forte sui modelli piccoli e thinking, nullo su granite4:3b. Per System One l'effetto è causale su "What do you see?" (deterministico) ma misurato su poche frasi | solido per gli LLM; locale per System One |
| 5 | **L'enum negli argomenti aiuta solo il modello che copia l'esempio della descrizione** (granite4:3b: `backpack` per "bag" e per "suitcase"; 48% → 97%). In media sui 4 LLM non è dimostrato | solido ma locale |
| 6 | **Più tool rallentano molto System One, poco gli LLM**, e l'accuratezza regge per quasi tutti; nessuna differenza dimostrabile di pendenza tra backend | solido |
| 7 | **La confidence di System One separa bene le scelte giuste dalle sbagliate** (AUROC 0,95-0,99): è un buon innesco per delegare a un modello più capace. La cascata simulata porta tev1:0.8b dall'88 al 95% | solido come segnale; la cascata a bordo non è misurata, e il punto 2 la rende dubbia con un System One da 3-4B |
| 8 | **Gli SLO di NCA (≤ 10 s, ≥ 95%).** In scelta singola li rispetta solo tev1:4b, sulle 18 query ext, e solo nella stima: 97,2% con IC esatto [93,0, 99,2]. Nessun modello li rispetta su tutti e tre gli intenti di NCA, né in multi-step | solido |
| 9 | **I modelli thinking non danno più correttezza a bordo**, ma costano tempo (decisione 8-14 s, risposta finale fino a 148 s) e crash (fino al 33% delle richieste) | solido |

---

## 2. Dati

### 2.1 Cosa è usato

| esperimento | cartella | periodo | modelli | stimoli | ruolo |
| --- | --- | --- | --- | --- | --- |
| scelta singola | `Benchmark/runs/` | 21/10-3/11 | 4 System One, 6 LLM (+ qwen3.5:4b quasi senza risposte) | 18 query ext (set 10-36 tool) + 3 legacy (5-36) | S1 contro LLM, numero di tool, SLO, confidence |
| rename, scelta singola | `Benchmark/runs_look_around2/` | 16-25/11 | 2 System One, 6 LLM | "What do you see?", "Which objects are in front of you?" | rename tra giornate (REPORT §3.3) |
| schema, prova bag | `Benchmark/runs_bag/` | 4/11 | granite4:3b, qwen3.5:2b | "Go towards the bag.", 3 varianti dello schema | schema |
| **T1-B** | `Benchmark/runs_t1b/` | 26-27/11 | 2 System One, 4 LLM | 8 frasi di percezione + 6 di controllo (nome); 4 frasi go_to (schema) | **nome e schema nello stesso run** |
| MultiStep | `MultiStepPlanning/runs/`, `runs_look_around/` | 9-16/11 | 2 System One, 5-7 LLM | 8 (5) piani da 2-3 tool | replica e rename nel multi-step |
| **T1-A+** | `MultiStepPlanning/runs_t1a/` | 26/11 | **4 System One, 7 LLM** | 8 piani da 2-3 tool, set 7-36 | **multi-step principale** |

In tutto 139 run e circa 16 900 richieste. Mappa completa delle cartelle e del loro stato: `LEGGIMI.md` alla radice.

### 2.2 Cosa è escluso, e perché

- **`Benchmark/runs_look_around/`** (primo tentativo col nome nuovo): per gli LLM il prompt era troncato a 2 050 token
  (`num_ctx` non impostato). Serve solo a stimare il costo della risposta finale degli LLM.
- **Run vuoti, interrotti o doppi**, e quelli nelle cartelle `*_scartati/`: motivi in REPORT §1.4. Le esclusioni del
  ricercatore sono state ricontrollate e sono tutte giustificate.
- **d1:latest e d1:3b** sono lo stesso modello (stesso digest) e sono uniti. **d1-omni:latest e tev1:0.8b** sono quasi
  identici alle versioni bf16 (98,7-98,9% di scelte uguali) e non sono contati come modelli in più.
- **qwen3.5:4b** non ha dati di accuratezza in scelta singola (147 richieste fallite su 150).
- **Nessun test a ZED spenta per scelta** (`NO_ZED`): il protocollo vuole la ZED accesa, la configurazione reale a
  bordo.

### 2.3 Condizioni da conoscere

- **ZED.** Doveva essere sempre accesa. Misurata nella potenza delle pause, si è fermata da sola durante diversi run,
  proprio con i modelli più grandi: spenta in 10 run su 51 a ottobre e in tutti i 7 del MultiStep del 9/11; fermata
  durante il run, o già spenta, in 5 modelli su 11 di T1-A+ e in 5 run su 10 di T1-B (REPORT §1.2 punto 11, REPORT_T1
  §1.4).
  - **Non cambia le scelte.** System One dà le stesse scelte con la ZED accesa o spenta: 11 celle identiche su 11 tra
    ottobre (accesa) e T1-B (spenta), e 75 piani su 75 nel MultiStep. Gli LLM non vedono la ZED: sono misurati in
    `selection_only`, e nel MultiStep i tool sono simulati.
  - **Cambia memoria, tempi ed energia.** Per questo tempi ed energia vanno confrontati tenendo conto dello stato della
    ZED.
- **Memoria.** La scheda ha 7,6 GB utilizzabili e 256 MB di swap. Con la ZED accesa i modelli da 3-4B lasciano meno di
  0,6 GB liberi; a volte il modello non si carica, a volte si ferma la ZED (§4.8).
- **Crash degli LLM.** "model runner has unexpectedly stopped" e simili. Arrivano a intervalli regolari (per esempio uno
  ogni 7-16 richieste per qwen3.5:0.8b), non per singola query. Sono contati a parte e mai come scelte sbagliate,
  tranne dove è detto: negli SLO e nelle colonne "fallite = errore".
- **Timeout** 120 s per i thinking a ottobre, 300 s dopo; nei run nuovi nessuna risposta ha superato 120 s.
- **Temperatura e seed** degli LLM non fissati: gli LLM non sono deterministici, nemmeno a input identico (REPORT §5.1
  punto 3).

---

## 3. Metodi

- **Unità di inferenza.** Le ripetizioni non sono campioni indipendenti: per System One cambiano solo l'ordine dei tool.
  L'unità è la **frase** (query); per il confronto tra backend è il **modello**.
  - Accuratezza per modello = media dei tassi per frase, con IC bootstrap sulle frasi.
  - S1 contro LLM = permutazione esatta tra modelli.
  - Le percentuali sono sulle risposte; le fallite sono contate a parte.
- **Tempi.**
  - Tempo di decisione = scelta di tool e argomenti, senza esecuzione del tool. Per System One comprende le chiamate del
    planner al robot.
  - Per gli LLM la richiesta subito dopo un crash esce dai tempi, oppure il ricaricamento (`load_s`) è sottratto dove è
    registrato.
  - Multi-step: tempo del piano (end-to-end di quel banco, tool simulati) e tempo fino all'ultimo tool.
- **Confronti appaiati** (rename, schema): stessa frase, set e ripetizione, quindi stesso ordine dei tool. McNemar
  esatto con correzione di Holm; differenza nelle differenze contro le frasi di controllo.
- **GLMM.** Regressione logistica a effetti misti, bayesiana con MCMC (bambi/PyMC): frase come effetto casuale, modello
  con intercetta e pendenza casuali, come fissato in REVISIONE §5. Il piano diceva `glmer` o `brms`; R non è installato
  e bambi è l'equivalente Python di brms. Le stime variazionali di REPORT e REVISIONE sono sostituite (§7).
- **SLO di NCA** (correttezza ≥ 95% contando le fallite come errori, latenza media ≤ 10 s): con IC esatti
  (Clopper-Pearson).
- **Due correttezze affiancate** (solo il tool, come NCA; tool + argomenti) e **due latenze** (decisione ed end-to-end,
  dove misurabile).

---

## 4. Risultati

### 4.1 Scelta singola: accuratezza, tempo, richieste fallite

Query ext, ripetizioni 1-2: stessi stimoli per tutti i modelli (verificato su 870 celle). 144 richieste per modello;
`out/q2.md`.

| modello | backend | accuratezza [IC frasi] | fallite | tempo di decisione |
| --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | S1 | 89,6% [83, 95] | 0 | 0,87 s |
| tev1:4b-q4_K_M | S1 | 97,2% [92, 100] | 0 | 4,03 s |
| d1:3b | S1 | 93,1% [83, 100] | 0 | 2,20 s |
| d1-omni:600m-bf16 | S1 | 77,8% [59, 93] | 0 | 0,26 s |
| granite4:350m | LLM | 80,2% [65, 93] | 3,5% | 1,24 s |
| granite4:3b | LLM | 99,2% [98, 100] | 14,6% | 6,40 s |
| qwen3.5:0.8b-bf16 | LLM | 92,1% [85, 98] | 4,9% | 7,82 s |
| qwen3.5:2b-q8_0 | LLM | 94,6% [87, 100] | 16,0% | 10,16 s |
| nemotron-3-nano:4b-q4_K_M | LLM | 91,0% [82, 98] | 23,6% | 14,38 s |
| lfm2.5-thinking:1.2b-bf16 | LLM | 88,0% [77, 97] | 2,1% | 10,06 s |

- **S1 contro LLM** (4 contro 6 modelli): accuratezza 89,4% contro 90,9% (p = 0,76); tempo 1,19 s contro 6,71 s, LLM
  5,6 volte più lenti (p = 0,029); fallite 0% contro 10,8% (p = 0,038).
- **Query legacy** (le 3 di NCA): stessa conclusione, 67,2% contro 65,8% (p = 0,89), 0,93 s contro 7,69 s (p = 0,019).
- **I punti deboli sono del modello, non del backend.** d1-omni sbaglia go_to e la percezione, granite4:350m chiama un
  tool anche per "Tell me a joke", nemotron inventa nomi (4,5%). La varianza frase × modello è la componente più grande:
  ogni modello sbaglia frasi diverse.
- **Senza le richieste dopo un crash** il tempo LLM scende (nemotron 14,4 → 9,9 s), ma il rapporto con S1 resta 4-5
  volte.
- **Errori XML di nemotron** (15 chiamate malformate): sono errori del modello. Contati come sbagliati, nemotron scende
  da 91,0% a 81,2%.

**GLMM con MCMC** (`out/q2_paper.md`): `y ~ s1 * l2n + (1 + l2n | modello) + (1 | frase) + (1 | frase:modello)`,
scala logit, 4 catene × 2000, 0 divergenze, R-hat 1,000.

| variante | s1 (a N medio) [HDI 95%] | s1:l2n (pendenza in più per System One) [HDI 95%] | sd pendenza per modello | sd frase × modello |
| --- | --- | --- | --- | --- |
| G1: ext, ripetizioni 1-2, 4 S1 + 6 LLM | −0,07 [−2,23, +2,03] | −0,90 [−2,47, +0,93] | 1,18 | 2,74 |
| G2: G1 senza tev1:0.8b | +0,12 [−2,35, +2,70] | −0,41 [−1,96, +1,28] | 0,88 | 2,94 |
| G3: ripetizioni 1-10, 4 S1 + 2 granite | +0,00 [−3,49, +3,43] | −0,31 [−2,13, +1,54] | 1,35 | 3,05 |

- **Nessuna differenza tra backend, né nel livello né nella pendenza col numero di tool.**
- Quello che varia è il modello: la pendenza cambia da modello a modello (sd 0,9-1,4), e la componente più grande è la
  combinazione frase × modello.
- **Le stime variazionali erano troppo sicure.** REPORT e REVISIONE davano per l'interazione −1,35 (sd 0,29) o, con la
  pendenza casuale, −1,04 (0,30). Con MCMC sui dati di quest'ultima la sd è 0,84 e l'HDI comprende lo zero. La lettura
  di REVISIONE §1.1 ("nessuna differenza dimostrabile nella pendenza; tev1:0.8b crolla a 36 tool") è confermata, ed è
  ora quella principale.

### 4.2 Numero di tool

| | scelta singola, dal set più piccolo a 36 tool | multi-step (T1-A+), da 7 a 36 tool |
| --- | --- | --- |
| tempo System One | 1,7-3,9 volte (tev1:4b 6,9 s a 36 tool) | 3,0-4,4 volte (d1-omni 1,4) |
| tempo LLM | 0,9-3,6 volte | 0,8-1,7 volte |
| accuratezza | stabile entro ±5 punti, tranne **tev1:0.8b −31 punti** [−45, −18] (sceglie a caso a 36 tool, pur con il prompt a 2 408 token su 8 192) | cala per **nemotron (−35)** e **granite4:350m (−25)**, gli altri tra −12 e +11 |

- Nessuna differenza dimostrabile tra backend nella pendenza: s1:l2n −0,90 [−2,47, +0,93] in scelta singola (§4.1),
  +0,15 [−0,49, +0,75] nel multi-step. Più tool peggiorano il piano per tutti (multi-step: −0,41 logit per raddoppio,
  HDI [−0,76, −0,06]).
- La posizione del tool nella lista pesa poco: System One 83,7% → 79,3% dal primo all'ultimo terzo, LLM piatti.
- Il contesto degli LLM regge: a 36 tool nemotron arriva all'85% di `num_ctx`, senza troncamento.

### 4.3 Pianificazione multi-step (T1-A+)

8 piani da 2-3 tool, 5 set, 3 ripetizioni, condizioni uniformi (nome, timeout, build); `REPORT_T1.md` §3.1.

| modello | piano giusto [IC frasi] | primo passo | fallite | tempo del piano |
| --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 (S1) | 10,0% [0, 23] | 49,2% | 0 | 2,5 s |
| tev1:4b-q4_K_M (S1) | 43,3% [18, 70] | 55,8% | 0 | 10,2 s |
| d1:3b (S1) | 50,2% [24, 77] | 66,1% | 3 | 2,1 s |
| d1-omni:600m-bf16 (S1) | 0,0% | 43,3% | 0 | 0,9 s |
| granite4:350m | 46,7% [25, 69] | 72,9% | 3 | 2,7 s |
| granite4:3b | **89,6%** [76, 98] | 98,1% | 9 | 8,7 s |
| qwen3.5:0.8b-bf16 | 74,4% [55, 92] | 87,4% | 12 | 28,3 s |
| qwen3.5:2b-q8_0 | 84,0% [67, 97] | 94,9% | 9 | 22,9 s |
| qwen3.5:4b-q4_K_M | 80,7% [56, 98] | 98,8% | 38 | 32,4 s |
| nemotron-3-nano:4b-q4_K_M | 48,8% [27, 72] | 70,2% | 40 | 21,8 s |
| lfm2.5-thinking:1.2b-bf16 | 54,0% [33, 74] | 75,9% | 4 | 45,4 s |

- **S1 contro LLM** (4 contro 7 modelli, p minimo 0,003):
  - piano giusto 25,9% contro 68,3% (p = 0,012); solo tool 28,8% contro 68,8% (p = 0,030); primo passo 53,6% contro
    85,5% (p = 0,006);
  - tempo del piano 2,6 s contro 17,4 s (p = 0,021).
  - Senza d1-omni (0%): piano giusto p = 0,042.
- **GLMM.** Coefficiente S1 −2,84 logit, HDI [−5,47, +0,02], P(S1 peggiore) = 0,97. La direzione è chiara, ma i modelli
  differiscono molto tra loro (sd 2,6): con 11 modelli la differenza tra backend è stimata con poca precisione.
- **Sovrapposizione.** d1:3b (50%) supera granite4:350m e nemotron e vale lfm2.5. Nessun System One si avvicina a
  granite4:3b o ai qwen3.5.
- **Come sbagliano.**
  - System One: tev1:0.8b e d1-omni ripetono lo stesso tool fino al limite di 5 passi (65 e 90 piani su 120). tev1:4b
    sbaglia la direzione in left_then_right (tool giusti 93%, piano 0%). Nessun System One completa la richiesta senza
    ordine "Check the battery and tell me what you see".
  - LLM: si fermano prima (`too_short`, fino al 21%).
  - System One vede solo l'elenco delle azioni fatte, l'LLM anche i risultati simulati dei tool: un'asimmetria del
    disegno da dichiarare.
- **Replica.** Sui 7 modelli già misurati il 9/11 (nome vecchio, ZED spenta) il piano giusto è simile: granite4:3b
  88,5 → 89,6%, qwen3.5:2b 80,4 → 84,0%, tev1:4b 36,7 → 43,3%, tev1:0.8b 10 → 10%.
- **Il rename non cambia la pianificazione.** Nel MultiStep del 9-16/11 la differenza nelle differenze contro le query di
  controllo è +1 punto [−10, 12] per gli LLM e +3 [−6, 12] per System One (REPORT §3.3).

### 4.4 Nome del tool (`get_zed_object_labels` → `look_around`)

Il rename ha cambiato solo il nome, la riga di esempio della descrizione e il `title`: verificato sul backup dell'11/11
(`analisi_indipendente/rename_backup_20261111/`).

**LLM: T1-B, le due versioni nello stesso run**, 8 frasi di percezione e 6 di controllo (`REPORT_T1.md` §3.2):

| modello | percezione: vecchio → nuovo | discordanti | p Holm | DiD [IC frasi] |
| --- | --- | --- | --- | --- |
| granite4:350m | 35% → 58% | 4 / 22 | 0,002 | +21 [−4, 49] |
| granite4:3b | 79% → 84% | 4 / 7 | 0,55 | +4 [−8, 17] |
| qwen3.5:0.8b-bf16 | 77% → 90% | 2 / 11 | 0,067 | +17 [4, 32] |
| lfm2.5-thinking:1.2b-bf16 | 32% → 61% | 1 / 22 | < 0,001 | +25 [13, 39] |
| **4 LLM insieme** | | | | **+17 [8, 28]** |

- Sui controlli nessuna differenza (tutti i p ≥ 0,5).
- **GLMM:** interazione nome × percezione +1,19 [0,32, 2,15], P > 0 = 0,994.
- **Robustezza.** Regge con la formula senza pendenza casuale, con i soli LLM (+1,10 [0,20, 1,98]), senza la frase che
  contiene "look around" (+1,06 [0,08, 1,95]; DiD +15 [6, 26]) e **con le sole coppie a ZED accesa** (DiD +20 [8, 31]).
- **Il meccanismo.** Col nome nuovo i modelli scelgono il tool di percezione al posto di "nessun tool" (lfm2.5 60 → 39%)
  o di `get_nodes` / `get_node_details` (granite4:350m 41 → 24%).
- **Eterogeneità.** L'effetto è eterogeneo tra modelli (granite4:3b ≈ 0) e tra frasi: alcune frasi peggiorano per
  singoli modelli.
- **Coerenza tra giornate.** T1-B conferma, dentro lo stesso run, la direzione dei confronti tra giornate del REPORT
  (qwen3.5:0.8b su "What do you see?" 42 → 84%).

**System One.**

- **REPORT §3.3** (stessi stimoli, a settimane di distanza). Su "What do you see?" tev1:0.8b passa da 62% a 78% (0 / 8
  coppie discordanti) e tev1:4b da 62% a 96% (0 / 17), con la probabilità del tool giusto che cresce di 0,21 e 0,27.
  Le scelte di System One si ripetono tra giornate e con la ZED accesa o spenta, quindi l'effetto è del nome. Vale però
  per una frase sola ("Which objects are in front of you?" era già al 100%).
- **T1-B.** d1:3b non ha risposte. tev1:4b ha 14 coppie di percezione, con 4 discordanti tutte a favore del nome nuovo e
  la probabilità che cresce di 0,18: coerente, ma insufficiente (p = 0,125).
- Il braccio System One di T1-B non si rifà: richiederebbe la ZED spenta, esclusa dal protocollo (§2.2).

### 4.5 Schema degli argomenti (enum su `target_object`)

| prova | modello | server → enum (tool + argomento) | discordanti |
| --- | --- | --- | --- |
| bag, 4/11 ("Go towards the bag.", 5 set) | granite4:3b | 24% → 100% (neutral 71%) | 0 / 31 |
| | qwen3.5:2b | 48% → 95% (neutral 57%) | 1 / 20 |
| T1-B (4 frasi go_to, set L1 e all) | granite4:3b | 48% → 97% | 0 / 14 |
| | qwen3.5:0.8b | 61% → 79% | 4 / 10 |
| | granite4:350m | 69% → 62% | 4 / 1 |
| | lfm2.5 | 71% → 75% | 0 / 1 |

- **Il meccanismo è la copia dell'esempio.** L'esempio "a backpack" della descrizione finisce nell'argomento: granite4:3b
  scrive `backpack` per "bag" (5 su 7) e anche per "suitcase" (5 su 8). Togliere l'esempio (neutral) basta a granite4:3b
  (24 → 71%); l'enum lo porta al 100%.
- **Non è un effetto generale.** granite4:350m e lfm2.5 scrivono già l'oggetto giusto; i loro errori sono tool sbagliati
  o nessun tool. Nel GLMM l'effetto medio dell'enum sui 4 LLM non è distinguibile da zero (+0,63 [−1,08, 2,23]) e varia
  molto tra modelli (sd 1,59).
- **Per il confronto con System One.** Il suo vantaggio su "Go towards the bag." viene dal vocabolario chiuso degli
  argomenti più che dal tipo di modello: dato lo stesso vocabolario, granite4:3b e qwen3.5:2b arrivano al 95-100%.

### 4.6 La confidence di System One come innesco per delegare

Query ext, 720 richieste per modello; REVISIONE §2.2, `out/rev.md` D.

| modello | AUROC confidence [IC frasi] | ECE | cascata verso granite4:3b (soglia 0,7 fissata prima) | tempo medio |
| --- | --- | --- | --- | --- |
| tev1:0.8b | 0,95 [0,89, 0,99] | 0,105 | 88,1% → **95,1%** (28% delegate) | 3,8 s |
| tev1:4b | 0,99 [0,97, 0,99] | 0,020 | 97,6% → 98,8% (2%) | 4,3 s |
| d1:3b | 0,95 [0,90, 1,00] | 0,065 | 94,3% → 96,8% (14%) | 4,0 s |
| d1-omni:600m | 0,96 [0,90, 1,00] | 0,122 | 77,9% → 94,0% (39%) | 4,3 s |
| granite4:3b da solo | | | 85,6% (fallite = errore) | 9,6 s |

Limiti:

1. **Gli intenti di NCA ribaltano il quadro.** Su "Go towards the bag." la cascata peggiora, perché granite4:3b con lo
   schema del server scrive `backpack`; su "What do you see?" col nome vecchio sbagliano entrambi.
2. **La simulazione combina run separati.** A bordo i due modelli dovrebbero stare insieme con la ZED. Dato il §4.8, con
   un System One da 3-4B più granite4:3b è improbabile. Resta da provare con un System One piccolo (tev1:0.8b, 1,6 GB);
   altrimenti si paga il ricaricamento.
3. **Calibrazione.** La confidence è un buon ordinamento ma è calibrata (ECE basso) solo per tev1:4b.

### 4.7 SLO di NCA (correttezza ≥ 95% contando le fallite, latenza media ≤ 10 s)

`out/q2_paper.md`. La latenza è il tempo di decisione medio, ricaricamenti dopo un crash compresi, come li
vedrebbe un servizio. Per gli LLM è un limite inferiore dell'end-to-end di NCA.

**Scelta singola, query ext** (144 richieste per modello, IC esatti):

| modello | correttezza [IC esatto] | latenza media | SLO |
| --- | --- | --- | --- |
| tev1:4b (S1) | **97,2% [93,0, 99,2]** | 4,3 s | **sì nella stima**, non dimostrato (IC sotto il 95%) |
| d1:3b (S1) | 93,1% [87,6, 96,6] | 2,8 s | latenza sì, correttezza no |
| tev1:0.8b (S1) | 89,6% [83,4, 94,1] | 0,9 s | latenza sì |
| d1-omni:600m (S1) | 77,8% [70,1, 84,3] | 0,3 s | latenza sì |
| granite4:350m | 77,8% [70,1, 84,3] | 1,5 s | latenza sì |
| qwen3.5:0.8b | 87,5% [81,0, 92,4] | 10,4 s | no |
| lfm2.5 | 86,1% [79,4, 91,3] | 13,5 s | no |
| granite4:3b | 84,7% [77,8, 90,2] (99,2% sulle risposte) | 11,5 s (circa 5,9 s senza ricaricamenti) | no: crash e ricaricamenti |
| qwen3.5:2b | 79,9% [72,4, 86,1] | 17,1 s | no |
| nemotron | 68,8% [60,5, 76,2] | 18,8 s | no |

**I tre intenti di NCA** (50 richieste per modello e intento):

| modello | "Go towards the bag." | "What do you see?" (nome vecchio) | intento semplice |
| --- | --- | --- | --- |
| tev1:4b (S1) | 98% [89, 100], 4,5 s | **62% [47, 75]** | 100%, 3,6 s |
| d1:3b (S1) | 100% [93, 100], 1,1 s | **12% [5, 24]** | 100%, 2,6 s |
| granite4:350m | 90%, 1,8 s | 26% | 96%, 1,1 s |
| granite4:3b | **16%** (scrive `backpack`), 8,7 s | 70%, 11,3 s | 96%, 5,9 s |
| qwen3.5 0,8b / 2b | 40% / 30% | 44% / 66% | 94% / 94% |
| lfm2.5 | 74%, 22,4 s | 12%, 20,9 s | 72%, 20,5 s |

- **Nessun modello rispetta lo SLO di correttezza su tutti e tre gli intenti.**
- "What do you see?" col nome vecchio è il collo di bottiglia per tutti. Col nome nuovo tev1:4b arriva al 96% (§4.4).
- Su "Go towards the bag." i System One vincono grazie al vocabolario chiuso degli argomenti (§4.5).

**Multi-step (T1-A+): nessun modello li rispetta.** Il più vicino è granite4:3b: 83,3% [75, 90] e 9,7 s di media
(rispetta la latenza in 5 frasi su 8). d1:3b è veloce (2,9 s) ma corretto al 48%.

**Latenza end-to-end.** Per System One la risposta è formattata senza modello: l'end-to-end è la decisione più
l'esecuzione del tool. Per gli LLM la chiamata che scrive la risposta finale costa da 0,5 s (granite4:350m) a 76-148 s
(qwen3.5). Il vantaggio end-to-end di System One è quindi più grande di quello sulla sola decisione. Nel multi-step
la chiamata di chiusura è il 30-50% del tempo del piano degli LLM.

### 4.8 Fattibilità a bordo: memoria, ZED, crash, energia

- **System One da 3-4B e ZED.**
  - A ottobre tev1:4b e d1:3b hanno girato con la ZED accesa, lasciando 576-615 MiB liberi.
  - Il 26/11, nel MultiStep, tev1:4b sì; d1:3b ha fallito 3 richieste e ha risposto solo dopo che la ZED si è fermata.
  - Il 26-27/11, nella scelta singola (T1-B, con il server MCP che esegue i tool), d1:3b non si è mai caricato e tev1:4b
    solo dopo che la ZED si è fermata.
  - Il controllo di memoria del client lasciava passare entrambi (circa 4,5-5 GB disponibili all'avvio). L'errore è
    `signal: terminated` (SIGTERM), che non è il killer di memoria del kernel (SIGKILL): probabilmente è Ollama a fermare
    il runner. Non è verificato.
- **LLM e ZED.** Con granite4:3b, qwen3.5:2b e 4b e nemotron la ZED si è fermata durante il run: anche gli LLM da 2-4B
  sono in competizione per la memoria con la camera.
- **Crash degli LLM.** 2-24% delle richieste in scelta singola, fino al 33% nel multi-step (nemotron, qwen3.5:4b). System
  One non ha crash durante il run: i suoi fallimenti sono al caricamento, quando la memoria non basta.
- **Energia per decisione** (tutta la scheda, mediana): System One 1,1 J (d1-omni) - 40 J (tev1:4b); LLM 12 J
  (granite4:350m) - 240 J (nemotron). In multi-step: 10-124 J contro 33-987 J per piano. La differenza viene dal tempo:
  la potenza media è simile (System One 5-13 W, LLM 10-20 W).

---

## 5. Cosa si può scrivere nel paper

| affermazione | si può dire? | come |
| --- | --- | --- |
| In single-step, System One sceglie il tool bene quanto i piccoli LLM, molto più in fretta e con meno energia | **sì** | "accuratezza simile (89 contro 91%), tempo di decisione 5,6 volte minore, 0 crash durante i run" |
| System One rende praticabile la scelta del tool a bordo | **con una condizione** | vale senza riserve per i System One piccoli; quelli da 3-4B sono al limite della memoria con la camera accesa, e in una delle due configurazioni del 26-27/11 non si sono caricati |
| System One rispetta gli SLO di NCA | **in parte** | solo tev1:4b sulle query ext (97,2%, IC esatto [93,0, 99,2]: stimato, non dimostrato); nessuno su tutti e tre gli intenti di NCA |
| Per il multi-step serve un modello generativo | **sì, in media** | "i 4 System One pianificano peggio dei 7 LLM (26 contro 68%); il migliore vale gli LLM più deboli" |
| A bordo basta un SLM non-thinking da 3B | **no; "il compromesso migliore"** | granite4:3b: 90% sulle risposte, 83% contando i crash, 9,7 s |
| I thinking non valgono il costo su 8 GB | **sì** | correttezza uguale o minore di granite4:3b, con 2,5-5 volte il suo tempo nel multi-step e crash fino al 33% |
| Il nome del tool conta | **sì, per gli LLM piccoli e sulle richieste di percezione** | effetto nello stesso run con controlli; per System One causale ma su una frase |
| Lo schema (esempi, enum) conta | **sì, per i modelli che copiano l'esempio** | granite4:3b; non un effetto medio degli LLM |
| La confidence di System One può decidere quando delegare | **come segnale sì; come architettura no** | AUROC 0,95-0,99; la cascata a bordo non è misurata |
| Più tool peggiorano System One più degli LLM | **no** | pesa sui tempi; sull'accuratezza nessuna differenza di pendenza tra backend |

---

## 6. Limiti

1. **Poche frasi, scritte da noi, in inglese.** 18 query ext in 11 gruppi di tool, 3 legacy, 14 frasi per il nome, 4 go_to,
   8 piani. L'inferenza è condizionata a queste frasi.
2. **Pochi modelli.** 4 System One contro 6-7 LLM: i test tra backend hanno poca potenza, e quantizzazione e dimensione
   sono confuse con il backend (q4_K_M, q8_0 e bf16 in entrambi i gruppi).
3. **System One nel braccio nome di T1-B quasi assente**, per memoria (§4.4, §4.8).
4. **Condizioni non uniformi:** ZED (§2.3), giornate, temperatura e seed degli LLM non fissati, timeout di ottobre. Le
   scelte non ne dipendono; tempi, energia e crash sì.
5. **Correttezza della scelta, non successo del compito:** nessun tool che muove il robot è eseguito, e nel multi-step i
   tool sono simulati.
6. **Energia di tutta la scheda**, campionata a 1 Hz.
7. **GLMM bayesiano con bambi** invece di `glmer`/`brms`; prior predefiniti di bambi.
8. **Continuità con NCA non risolta.** Lo stesso modello (lfm2.5) sugli stessi intenti ha qui 78 / 12 / 77% (tool giusto)
   contro 100 / 0 / 0% in NCA. Ipotesi: prompt troncato in NCA. Il test T1-C non è stato fatto.

---

## 7. Cosa cambia rispetto ai documenti precedenti

| documento | prima | ora |
| --- | --- | --- |
| REPORT §3.1, REVISIONE §1.1 | GLMM variazionale (statsmodels), instabile con pochi modelli | GLMM con MCMC (§4.1) |
| REPORT §3.2 | multi-step con 2 System One, p minimo 0,048 | T1-A+: 4 System One, p = 0,012; i run del 9/11 diventano una replica |
| REPORT §3.3 | rename su 2 frasi, senza controlli per gli LLM | T1-B: 14 frasi con controlli nello stesso run |
| REPORT §3.4 | enum su 1 frase e 2 modelli | 4 frasi e 4 LLM; effetto solo su granite4:3b |
| REPORT §1.3 | descrizione vecchia non verificabile | verificata sul backup: cambia solo l'esempio |
| REPORT §2.3, §1.2 | "System One è deterministico" | le scelte si ripetono tra sessioni; le probabilità oscillano fino a 0,10 (REPORT_T1 §1.3) |
| REPORT §3.1, REVISIONE §1.4 | "S1 0% richieste fallite" | 0 durante i run, ma fallimenti al caricamento con la ZED accesa (T1-B) |
| REVISIONE §2.2 | cascata da misurare a bordo | per un System One da 3-4B è dubbia per memoria |
| REVISIONE §2.1 | SLO senza IC | con IC esatti (§4.7) |

---

## 8. Riproducibilità

- `analisi_indipendente/run_all.sh` rifà tutto dai dati grezzi, che legge senza modificarli:
  - script 01-11: dati fino al 25/11;
  - 12-15: test T1;
  - 16: GLMM con MCMC e SLO della scelta singola.
- Uscite in `out/`. Gli script 01-11 riproducono byte per byte i numeri del 25/11 dopo il riordino del 30/11.
- **Software:** Python 3.10 nel `.venv` della cartella (pandas, numpy, scipy, statsmodels, bambi 0.15, PyMC 5.25, numba).
  I GLMM richiedono `PYTENSOR_FLAGS=mode=NUMBA,cxx=` (impostato negli script), perché il linker dell'Xcode attuale
  rifiuta un'opzione di PyTensor. 15 e 16 impiegano da decine di minuti a più di un'ora.
- **Deviazioni dal piano di REVISIONE §5:** REPORT_T1 §2.3.
