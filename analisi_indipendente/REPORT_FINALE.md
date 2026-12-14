# System One contro piccoli LLM per la scelta dei tool a bordo del ROSbot XL

Rapporto finale dell'analisi indipendente, 30/11/2026, aggiornato l'11/12/2026 con la campagna R. Dati: tutti i run
fino al 27/11/2026 (§1-8) e la campagna R del 03-11/12/2026 (§9).

Questo documento riunisce in un solo testo `REPORT.md` (dati fino al 25/11), `REVISIONE.md` (autocritica, analisi
aggiuntive, piano), `REPORT_T1.md` (test T1-A+ e T1-B) e `REPORT_R.md` (campagna R, ora §9). Dove dicono cose diverse
vale questo; le differenze sono elencate nel §7. I dettagli, le tabelle complete e i controlli restano nei tre documenti e nelle uscite di `out/`, che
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

**Campagna R (03-11/12, §9): cosa conferma e cosa cambia.** Tutti i blocchi in una sola campagna, ZED sempre accesa,
Ollama 0.40.9, 15 modelli (nuovi d3:2b, kev, llama3.2, phi4-mini).

| # | risultato | rispetto ai punti sopra |
| --- | --- | --- |
| 10 | **I tre intenti di NCA (R2): System One più accurati e più veloci.** Pass sulle risposte 91,3% contro 70,3% (p = 0,0083, il minimo possibile con 3 contro 7); con le fallite come errori 90,7% contro 60,9%; tempo 0,92 s contro 5,72 s (p = 0,017). d3:2b fa 100% sui tre intenti | nuovo: i tre intenti nello stesso run, a ZED accesa |
| 11 | **Scelta singola ext (R1): stessa accuratezza sulle risposte** (94,2% contro 92,9%, p = 0,79); contando le fallite System One avanti (94,2% contro 85,3%, p = 0,054; GLMM +1,69 logit [+0,08, +3,16]) | conferma 1 |
| 12 | **MultiStep (R3): LLM meglio, non dimostrato con 3 System One** (42,5% contro 71,0%, p = 0,14), System One 5,7 volte più veloci. Più tool, meno piani giusti per tutti (GLMM −0,57 logit per raddoppio [−1,07, −0,10]) | conferma la direzione di 3 |
| 13 | **Nome del tool (R4): `look_around` aiuta sulla percezione in 7 modelli su 8**, nessun effetto sui controlli. DiD System One +37,5 punti [20, 53], LLM +17,0 [6, 30] | conferma 4 per gli LLM e lo estende ai System One (48 coppie per modello, ZED accesa) |
| 14 | **Schema (R5): l'enum sposta il pass di +10,7 punti sulle coppie** (GLMM +0,89 logit [+0,06, +1,77]), soprattutto sull'argomento; nessun modello da solo dopo Holm | rivede 5: un effetto medio piccolo c'è |
| 15 | **SLO di NCA:** d3:2b è l'unico modello che li rispetta nella stima su R1 (100%, IC esatto [97, 100]) | aggiorna 8: tev1:4b in R non risponde |
| 16 | **Fattibilità con ZED accesa, Ollama 0.40.9 ed earlyoom: entrano 3 System One su 6 e 7 LLM su 10** (2 in parte). tev1:4b, d1-omni e kev no. 1 060 fallite su 1 130 coincidono con un SIGTERM di earlyoom al modello | aggiorna 2: d1:3b ora entra, tev1:4b e d1-omni no; Ollama ed earlyoom non sono separabili |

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
| **Campagna R** | `Benchmark/runs_campagnaR/` | 3-11/12 | 6 System One, 10 LLM (nei confronti 3 e 5-7) | blocchi R1-R5 (§9.2.1) | **tutto in una campagna, ZED accesa** (§9) |

Fino al 27/11, in tutto 139 run e circa 16 900 richieste. Mappa completa delle cartelle e del loro stato: `LEGGIMI.md` alla radice.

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
- **Campagna R.** R4 misura il nome nello stesso run con la ZED accesa: 48 coppie per ciascuno di 3 System One, effetto
  in tutti e tre (p_Holm ≤ 0,002), DiD +37,5 punti [20, 53] (§9.4.4).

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
- **Campagna R.** Con Ollama 0.40.9 ed earlyoom che protegge la camera, d1:3b risponde sempre, mentre tev1:4b, d1-omni
  e kev non rispondono mai (§9.5).

---

## 5. Cosa si può scrivere nel paper

| affermazione | si può dire? | come |
| --- | --- | --- |
| In single-step, System One sceglie il tool bene quanto i piccoli LLM, molto più in fretta e con meno energia | **sì** | "accuratezza simile (89 contro 91%), tempo di decisione 5,6 volte minore, 0 crash durante i run" |
| System One rende praticabile la scelta del tool a bordo | **con una condizione** | vale senza riserve per i System One piccoli; quelli da 3-4B sono al limite della memoria con la camera accesa: nel 26-27/11 d1:3b non si è caricato, nella campagna R tev1:4b (§9.5) |
| Sui tre intenti di NCA System One è più accurato e più veloce | **sì** | R2: 91,3 contro 70,3% sulle risposte (p = 0,0083), tempo 6,2 volte minore (§9.4.1) |
| System One rispetta gli SLO di NCA | **in parte** | stimato, non dimostrato: tev1:4b sulle query ext a ottobre (97,2%, [93,0, 99,2]), d3:2b in R1 (100%, [97, 100]) e su due dei tre intenti di R2; nessuno su tutti e tre gli intenti |
| Per il multi-step serve un modello generativo | **sì, in media** | "i 4 System One pianificano peggio dei 7 LLM (26 contro 68%); il migliore vale gli LLM più deboli"; in R3 42,5 contro 71,0% (p = 0,14) |
| A bordo basta un SLM non-thinking da 3B | **no; "il compromesso migliore"** | granite4:3b: 90% sulle risposte, 83% contando i crash, 9,7 s |
| I thinking non valgono il costo su 8 GB | **sì** | correttezza uguale o minore di granite4:3b, con 2,5-5 volte il suo tempo nel multi-step e crash fino al 33% |
| Il nome del tool conta | **sì, sulle richieste di percezione, per System One e per gli LLM piccoli** | effetto nello stesso run con controlli; R4: DiD +37,5 punti per System One, +17,0 per gli LLM (§9.4.4) |
| Lo schema (esempi, enum) conta | **sì, soprattutto per i modelli che copiano l'esempio** | granite4:3b; in R5 un effetto medio di +10,7 punti sulle coppie, quasi tutto sull'argomento (§9.4.5) |
| La confidence di System One può decidere quando delegare | **come segnale sì; come architettura no** | AUROC 0,95-0,99; la cascata a bordo non è misurata |
| Più tool peggiorano System One più degli LLM | **no** | pesa sui tempi; sull'accuratezza nessuna differenza di pendenza tra backend |

---

## 6. Limiti

1. **Poche frasi, scritte da noi, in inglese.** 18 query ext in 11 gruppi di tool, 3 legacy, 14 frasi per il nome, 4 go_to,
   8 piani. L'inferenza è condizionata a queste frasi.
2. **Pochi modelli.** 4 System One contro 6-7 LLM: i test tra backend hanno poca potenza, e quantizzazione e dimensione
   sono confuse con il backend (q4_K_M, q8_0 e bf16 in entrambi i gruppi).
3. **System One nel braccio nome di T1-B quasi assente**, per memoria (§4.4, §4.8). Colmato dalla campagna R (§9.4.4).
4. **Condizioni non uniformi:** ZED (§2.3), giornate, temperatura e seed degli LLM non fissati, timeout di ottobre. Le
   scelte non ne dipendono; tempi, energia e crash sì.
5. **Correttezza della scelta, non successo del compito:** nessun tool che muove il robot è eseguito, e nel multi-step i
   tool sono simulati.
6. **Energia di tutta la scheda**, campionata a 1 Hz.
7. **GLMM bayesiano con bambi** invece di `glmer`/`brms`; prior predefiniti di bambi.
8. **Continuità con NCA non risolta.** Lo stesso modello (lfm2.5) sugli stessi intenti ha qui 78 / 12 / 77% (tool giusto)
   contro 100 / 0 / 0% in NCA. Ipotesi: prompt troncato in NCA. Il test T1-C non è stato fatto.
9. **Campagna R:** limiti propri nel §9.6 (3 System One soltanto, riavvio non pulito per una parte degli item, Ollama
   ed earlyoom confusi nella fattibilità).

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
| §4.4, REPORT_T1 §3.2 | nome per System One: 14 coppie di un solo modello, a ZED spenta | R4: 48 coppie per ciascuno di 3 System One, ZED accesa (§9.4.4) |
| §4.5 | enum: effetto medio sugli LLM non distinguibile da zero | R5: +0,89 logit [+0,06, +1,77], soprattutto sull'argomento (§9.4.6) |
| §4.7 | SLO stimato rispettato solo da tev1:4b | in R tev1:4b non risponde; d3:2b li rispetta su R1 (§9.4.2) |
| §4.8 | d1:3b non si carica con la ZED accesa | in R d1:3b risponde sempre; tev1:4b e d1-omni no (§9.5) |

---

## 8. Riproducibilità

- `analisi_indipendente/run_all.sh` rifà tutto dai dati grezzi, che legge senza modificarli:
  - script 01-11: dati fino al 25/11;
  - 12-15: test T1;
  - 16: GLMM con MCMC e SLO della scelta singola;
  - 20-27: campagna R (§9), uscite in `out/r/`; test in `tests/` (`python -m pytest tests/`).
- Uscite in `out/`. Gli script 01-11 riproducono byte per byte i numeri del 25/11 dopo il riordino del 30/11.
- **Software:** Python 3.10 nel `.venv` della cartella (pandas, numpy, scipy, statsmodels, bambi 0.15, PyMC 5.25, numba).
  I GLMM richiedono `PYTENSOR_FLAGS=mode=NUMBA,cxx=` (impostato negli script), perché il linker dell'Xcode attuale
  rifiuta un'opzione di PyTensor. 15, 16 e 27 impiegano da decine di minuti a più di un'ora.
- **Deviazioni dal piano di REVISIONE §5:** REPORT_T1 §2.3.

---

## 9. Campagna R (03-11/12/2026)

Rivalutazione decisa dopo T1, analizzata l'11/12/2026. Le regole di analisi (esiti, inclusione dei modelli, test) sono
state fissate e approvate prima di scrivere gli script. Dati: `Benchmark/runs_campagnaR/` (copiati dal robot l'11/12,
identici file per file). Script `20_r_carica.py`–`27_r_glmm.py` (in `run_all.sh`), test in `tests/test_r.py`, uscite in
`out/r/`. Rispetto ai §1-8: 15 modelli invece di 11 (nuovi d3:2b, kev, llama3.2, phi4-mini), Ollama 0.40.9, ZED sempre
accesa e protetta da earlyoom, e tutti i blocchi nella stessa campagna.

### 9.1 Riassunto

1. **Dati integri e condizioni sotto controllo.**
   - I 74 passi finali hanno le righe e le fallite che dichiara `esito.txt`.
   - Ogni modello ha un solo digest in tutti i blocchi.
   - Ollama è 0.40.9 ovunque; per gli LLM timeout 300 s e `num_ctx` 8192.
   - La ZED pubblica all'inizio e alla fine di ogni run di R1, R2, R4, R5 e delle ancore, ed è accesa nel 91-100%
     delle pause. In R3 i controlli "silent" sono isolati (§9.2.2).
   - Le 5 ancore (tev1:0.8b, dal 03/12 al 10/12) fanno la stessa scelta in tutte le 100 celle, tra loro e rispetto al
     16/11. Il sistema non si è spostato in tre settimane.
2. **Entrano in memoria con la ZED accesa 3 System One su 6 e 7 LLM su 10.**
   - Pienamente: tev1:0.8b, d1:3b, d3:2b, granite4:350m, lfm2.5, qwen3.5:0.8b, granite4:3b, qwen3.5:2b.
   - In parte: llama3.2 e nemotron (2 blocchi su 5).
   - No: tev1:4b, d1-omni, kev, phi4-mini, qwen3.5:4b.
   - Su 1 130 richieste fallite, 1 060 coincidono con un SIGTERM di earlyoom a `llama-server` e 16 sono timeout. Le
     altre 54 sono di nemotron, in un tentativo di cui il journal non è stato copiato.
   - Le fallite non dipendono dallo stimolo: non crescono con i tool nel prompt e dopo una fallita il modello ricaricato
     risponde.
3. **I tre intenti di NCA (R2): i System One sono più accurati e più veloci.**
   - Pass sulle risposte: 91,3% contro 70,3%, permutazione p = 0,0083 (il minimo possibile con 3 contro 7). Con le
     fallite come errori: 90,7% contro 60,9%.
   - Tempo di decisione 6,2 volte più basso (0,92 s contro 5,72 s, p = 0,017).
   - d3:2b fa 100% su tutti e tre gli intenti.
4. **Scelta singola sulle 18 query ext (R1): nessuna differenza di accuratezza sulle risposte.**
   - 94,2% contro 92,9%, p = 0,79.
   - Con le fallite come errori i System One passano avanti (94,2% contro 85,3%, p = 0,054), perché non perdono
     richieste.
   - Il tempo è 4,5 volte più basso (p = 0,054).
   - d3:2b è l'unico modello con SLO di NCA stimato rispettato: 100%, IC [97, 100], 1,6 s.
5. **MultiStep (R3): gli LLM pianificano meglio, ma con 3 System One la differenza non è dimostrata.**
   - Piano giusto: 42,5% contro 71,0%, p = 0,14. I System One sono 5,7 volte più veloci (p = 0,054).
   - d3:2b (67,5%) è il miglior System One: supera granite4:350m, lfm2.5 e qwen3.5:0.8b, ma resta sotto granite4:3b
     (88,7%) e qwen3.5:2b (87,1%).
   - Nessun modello rispetta gli SLO in multi-step.
   - Stessa direzione di T1-A+, con valori per modello quasi identici.
6. **Nome del tool (R4): `look_around` aiuta sulle frasi di percezione in 7 modelli su 8 e non tocca i controlli.**
   - Differenza nelle differenze: System One +37,5 punti, IC [20, 53] sulle frasi; LLM +17,0 [6, 30].
   - Per i System One questo chiude la lacuna di T1-B (lì 14 coppie di un solo modello a ZED spenta): ora sono 48
     coppie per ciascuno dei 3 modelli, tutte con risposta e a ZED accesa, con p_Holm ≤ 0,002 su ognuno.
   - Fa eccezione granite4:3b (−1,6 punti), come in T1-B.
7. **Schema di go_to (R5): l'enum sposta il pass in media di +10,7 punti sulle coppie, ma per nessun modello da solo
   dopo Holm.** granite4:3b (+20,7, p = 0,031, p_Holm = 0,22) e qwen3.5:2b (+19,4) sono i più sensibili. Il GLMM è nel
   §9.4.6.
8. **Da dichiarare.**
   - Gli item 07-14 sono ripartiti senza riavvio pulito, ma senza più fallite.
   - Il "non entra" di tev1:4b e d1-omni è nuovo rispetto a T1-A+ (Ollama 0.40.6), dove con la ZED accesa
     rispondevano: vedi §9.5.


### 9.2 Dati

#### 9.2.1 Cosa c'è

| blocco | cosa | richieste per modello | passi finali |
| --- | --- | --- | --- |
| R2 | simple, medium, hard × 5 livelli (5-6, 10, 18, 25, 36 tool) × 10 | 150 | 15 |
| R1 | 18 query ext × L1, L3, L4, all × 2 | 144 | 15 |
| R4 | 14 frasi × 2 nomi × L1, all × 3 (S1) o 5 (LLM) | 168 / 280 | 15 |
| R5 | 4 frasi go_to × server/enum × L1, all × 5 (solo LLM) | 80 | 9 |
| R3 | 8 frasi MultiStep × 5 set × 3 | 120 | 15 |
| ancora | tev1:0.8b, medium e see_en × 5 livelli × 10 | 100 | 5 |

Per ogni passo vale l'ultimo tentativo avviato (`stato.csv`). La q6_K di llama3.2 non entra: il suo R2 ha avuto il 67%
di fallite e la regola del piano l'ha sostituita con la q4_K_M. lfm3 non c'è (download fallito; serve Ollama > 0.40.9).
Fonte: `out/r/r_integrita.md`.

#### 9.2.2 Integrità

- **Conteggi.** Righe e fallite contate dagli script coincidono con `esito.txt` in 74 passi su 74.
- **Modelli.** Un solo digest per modello in tutti i blocchi. Gli 11 modelli già misurati hanno gli stessi digest dei
  run di ottobre-novembre e di T1-A+; d3, kev-b2048, llama3.2 e phi4-mini non hanno precedenti.
- **Opzioni.** Ollama 0.40.9 per tutti; LLM con timeout 300 s, `num_ctx` 8192 e `selection_only`.
- **ZED.** `zed_at_start` e `zed_at_end` sono `publishing` in tutti i run dei blocchi R1, R2, R4, R5 e delle ancore.
  Nelle pause prima delle richieste la ZED risulta accesa dal 91% al 100% delle volte. In R3, dove i tool sono simulati e
  la ZED conta solo per memoria e carico, `zed.csv` ha 2-5 controlli "silent" su 130-170 in qwen3.5:0.8b, qwen3.5:2b e
  nemotron, mai due di fila. La campagna ha chiuso quei passi come `zed`, ma i dati sono completi.

#### 9.2.3 Ancore

Le 5 ancore hanno 87 pass su 100, 0 fallite e la stessa scelta in ogni cella. Contro il 16/11 (`runs_look_around2`,
stessi stimoli): 100 celle su 100 uguali, e la probabilità del tool giusto cambia al massimo di 0,013. Il tempo di
decisione mediano va da 0,59 a 0,67 s. Fonte: `out/r/r_validita.md` (i).

#### 9.2.4 Richieste fallite

| causa | richieste |
| --- | --- |
| SIGTERM di earlyoom a `llama-server` durante la richiesta (± 2 s) | 1 060 |
| timeout del client (300 s) | 16 (15 di lfm2.5, 1 di granite4:350m) |
| journal non disponibile (nemotron R3, tentativo del 09/12) | 54 |

- **earlyoom ha ucciso solo il modello.** Unica eccezione kev, dove ha colpito anche `ros2` (2 volte), `tailscaled` e
  `nvargus-daemon`. La protezione della ZED decisa il 02/12 ha funzionato.
- **Le fallite non dipendono dallo stimolo.** Sui blocchi inclusi degli LLM la quota di fallite non cresce con il
  numero di tool: ogni raddoppio moltiplica l'odds per 0,85 [0,78; 0,94].
- **Dopo una fallita la richiesta successiva quasi sempre riesce.** granite4:3b: 0% di fallite dopo una fallita contro
  16% dopo una risposta; qwen3.5:2b: 0% contro 18%; nemotron: 8% contro 47%. Il modello viene ricaricato e la memoria si
  libera; la fallita viene dalla memoria che cresce nel tempo, non dalla richiesta.
- **Conseguenza.** Il bias di selezione dell'esito "sulle risposte" è piccolo. Il piano di analisi, scritto prima dei
  dati, ipotizzava il contrario (fallite concentrate sui prompt lunghi): i dati lo smentiscono.

Fonte: `out/r/r_fattibilita.md`.

### 9.3 Metodi

- **Esiti** (fissati nel piano di analisi prima di scrivere gli script):
  - fattibilità (quota di richieste con risposta);
  - accuratezza sulle sole risposte (primario);
  - accuratezza con le fallite come errori (sensibilità).
- **Inclusione nei confronti:** un modello entra in un blocco se il tentativo finale ha `status=ok` (nessun
  interruttore, nessun run incompleto). La regola guarda solo la fattibilità.
- **Unità.** Le stesse delle analisi precedenti:
  - la query o la frase per le medie (ogni frase pesa uguale, IC bootstrap sulle frasi);
  - il modello per il confronto S1 contro LLM (permutazione esatta tra modelli, bilaterale).
  - Con 3 System One contro 5 LLM il p minimo è 1/56 = 0,018; contro 7 LLM (R2) è 1/120 = 0,0083.
- **Tempi.** Tempo di decisione come in T1: System One = latenza − tool eseguito, senza la richiesta subito dopo una
  fallita (ricaricamento); LLM = `selection_s − load_s`. MultiStep: piano intero meno il caricamento.
- **SLO di NCA:** correttezza ≥ 95% contando le fallite e tempo medio ≤ 10 s, con IC esatti.
- **R4 e R5:** McNemar esatto sulle coppie (stessa frase, set e ripetizione, quindi stesso ordine dei tool) con Holm
  per famiglia, e differenza nelle differenze percezione − controllo con le frasi come unità.
- **GLMM:** bayesiani con MCMC (bambi), stesse formule di T1.

#### 9.3.1 Deviazioni dal piano

- **Ripetibilità.** Le 10 richieste identiche per i System One (blocco R6 del piano) non sono state eseguite: R2 ha 150 righe per
  modello. Al loro posto c'è la coerenza tra le 10 ripetizioni di R2, che hanno ordini dei tool diversi (§9.4.1).
- **Script.** Lo schema (R5) è nello stesso script del nome (`24_r_nome.py`); i GLMM sono in uno script loro
  (`27_r_glmm.py`).
- **Disposizione del modello.** Si legge dal journal di Ollama ("offloaded X/Y layers to GPU"), non da `ollama ps`,
  che dopo il riavvio è vuoto.

### 9.4 Risultati

#### 9.4.1 R2: i tre intenti di NCA

Pass sulle risposte (%), modelli inclusi:

| modello | simple | medium | hard | media | fallite = errore | risposte | tempo (s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b | 96 | 80 | 72 | 82,7 | 82,7 | 100% | 0,67 |
| d1:3b | 100 | 74 | 100 | 91,3 | 91,3 | 100% | 1,28 |
| d3:2b | 100 | 100 | 100 | 100 | 98,0 | 98% | 0,91 |
| granite4:350m | 98 | 2 | 88 | 62,6 | 62,0 | 99% | 1,17 |
| lfm2.5 | 80 | 22 | 84 | 62,3 | 56,7 | 93% | 11,42 |
| qwen3.5:0.8b | 100 | 72 | 53 | 75,2 | 71,3 | 95% | 9,81 |
| granite4:3b | 100 | 93 | 31 | 74,8 | 66,0 | 89% | 4,41 |
| qwen3.5:2b | 100 | 84 | 34 | 72,7 | 62,7 | 87% | 9,39 |
| llama3.2:3b | 100 | 42 | 94 | 78,6 | 60,0 | 77% | 3,05 |
| nemotron | 86 | 100 | 12 | 66,1 | 47,3 | 71% | 12,12 |

- **Confronto tra modelli (permutazione).**
  - Media sui tre intenti: S1 91,3%, LLM 70,3%, +21,0 punti, p = 0,0083.
  - Con le fallite come errori: +29,8 punti, p = 0,0083.
  - Per intento la differenza è sempre a favore dei System One, ma da sola non è significativa (simple p = 0,72,
    medium p = 0,33, hard p = 0,14): ogni intento ha un LLM forte e uno debole.
  - Tempo: 0,92 s contro 5,72 s, p = 0,017.
- **SLO stimato (correttezza ≥ 95% e ≤ 10 s):**
  - d3:2b su hard e medium (simple 94%);
  - d1:3b su simple e hard;
  - tev1:0.8b, granite4:350m e qwen3.5:0.8b solo su simple;
  - nessun altro LLM su nessun intento.
  - Con n = 50 per intento lo SLO si può stimare, non dimostrare (50/50 ha limite inferiore 92,9%).
- **Coerenza tra le 10 ripetizioni (ordini dei tool diversi).**
  - d3:2b fa la stessa scelta in tutte le 15 celle; d1:3b in 12, tev1:0.8b in 7.
  - Gli LLM inclusi in 4-7 celle su 15, con la scelta più frequente al 59-79%.
- **Rispetto a ottobre (descrittivo).**
  - simple resta entro 6 punti per tutti i modelli in comune; hard entro 13 punti (granite4:3b 18% → 31%,
    qwen3.5:0.8b 43% → 53%).
  - medium, l'unico intento che usa il tool di percezione (a ottobre si chiamava get_zed_object_labels), cambia di
    più: sale per d1:3b (12% → 74%), qwen3.5:0.8b (46% → 72%), tev1:0.8b (62% → 80%) e granite4:3b (80% → 93%), ma
    scende per granite4:350m (26% → 2%).
  - Il cambio di nome è un candidato, ma qui è confuso con la ZED e con la giornata; l'effetto del nome a parità di
    tutto il resto è in R4 (§9.4.4).

Fonte: `out/r/r_nca.md`.

#### 9.4.2 R1: scelta singola, 18 query ext

| modello | pass (risposte) | IC | fallite = errore | risposte | tempo (s) | SLO |
| --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b | 88,9 | [81, 95] | 88,9 | 100% | 0,82 | no (89% [83, 94]) |
| d1:3b | 93,8 | [83, 100] | 93,8 | 100% | 1,84 | no (94% [88, 97]) |
| d3:2b | 100 | [100, 100] | 100 | 100% | 1,18 | **sì** (100% [97, 100]) |
| granite4:350m | 82,4 | [71, 92] | 80,6 | 98% | 1,36 | no |
| lfm2.5 | 92,8 | [86, 98] | 89,6 | 97% | 9,40 | no |
| qwen3.5:0.8b | 93,0 | [86, 99] | 88,2 | 94% | 7,94 | no |
| granite4:3b | 99,3 | [98, 100] | 84,7 | 85% | 5,92 | no |
| qwen3.5:2b | 97,2 | [92, 100] | 83,3 | 85% | 7,92 | no |

- **Confronto tra modelli (permutazione).**
  - Sulle risposte: S1 94,2%, LLM 92,9%, p = 0,79.
  - Con le fallite come errori: 94,2% contro 85,3%, p = 0,054.
  - Tempo: 1,21 s contro 5,44 s, p = 0,054.
  - Senza un System One alla volta il risultato non cambia (p da 0,48 a 0,86).
- **Per set.** Solo tev1:0.8b perde molto passando da 7 a 36 tool (97% → 67%); gli altri restano entro ±8 punti. Il
  tempo cresce da 1,2 a 4,2 volte.
- **Rispetto a ottobre (nome vecchio).** Valori quasi identici per i modelli in comune (entro 3 punti), tranne
  lfm2.5 (+5) e nemotron (−10, ora parziale).
- **Esclusi.** llama3.2 (81,5% sulle risposte), nemotron (81,1%) e phi4-mini (20%) non entrano nel confronto.

Fonte: `out/r/r_scelta_singola.md`.

#### 9.4.3 R3: MultiStep

| modello | piano giusto (risposte) | IC | primo passo | fallite | tempo del piano (s) |
| --- | --- | --- | --- | --- | --- |
| tev1:0.8b | 10,0 | [0, 23] | 49,2 | 0% | 2,37 |
| d1:3b | 50,0 | [25, 77] | 66,7 | 0% | 3,57 |
| d3:2b | 67,5 | [37, 93] | 80,8 | 0% | 2,60 |
| granite4:350m | 49,5 | [27, 72] | 76,1 | 2% | 2,96 |
| lfm2.5 | 60,1 | [39, 80] | 89,8 | 5% | 40,74 |
| qwen3.5:0.8b | 69,5 | [50, 86] | 80,5 | 10% | 32,61 |
| granite4:3b | 88,7 | [75, 100] | 96,7 | 12,5% | 11,27 |
| qwen3.5:2b | 87,1 | [74, 96] | 100 | 17,5% | 24,17 |

- **Confronto tra modelli (permutazione, 3 contro 5).**
  - Piano giusto: S1 42,5%, LLM 71,0%, −28,5 punti, p = 0,14.
  - Primo passo: 65,6% contro 88,6%, p = 0,071.
  - Tempo del piano: 2,80 s contro 16,07 s, 5,7 volte, p = 0,054.
- **SLO.** Nessun modello rispetta gli SLO: chi è veloce (System One, granite4:350m) sbaglia troppo, chi è accurato
  (granite4:3b 77% contando le fallite, 12,1 s) è lento.
- **Rispetto a T1-A+ (26/11).** Piano giusto quasi uguale per tutti i modelli in comune (tev1:0.8b 10,0 / 10,0;
  d1:3b 50,2 / 50,0; granite4:3b 89,6 / 88,7; qwen3.5:2b 84,0 / 87,1). Ora però la ZED è accesa anche per d1:3b,
  granite4:3b e qwen3.5:2b, che in T1-A+ avevano girato quasi tutto a ZED spenta. Le fallite crescono per granite4:3b
  (7,5% → 12,5%) e qwen3.5:2b (7,5% → 17,5%).

Fonte: `out/r/r_multistep.md`.

#### 9.4.4 R4: nome del tool

McNemar per modello sulle frasi di percezione (pass; a = get_zed_object_labels, b = look_around):

| modello | coppie | vecchio | nuovo | discordanti (a giusto / b giusto) | p_Holm |
| --- | --- | --- | --- | --- | --- |
| tev1:0.8b | 48 | 45,8 | 75,0 | 1 / 15 | 0,002 |
| d1:3b | 48 | 52,1 | 81,3 | 0 / 14 | 0,001 |
| d3:2b | 48 | 39,6 | 93,8 | 0 / 26 | < 0,001 |
| granite4:350m | 77 | 36,4 | 61,0 | 3 / 22 | 0,001 |
| lfm2.5 | 75 | 26,7 | 53,3 | 0 / 20 | < 0,001 |
| qwen3.5:0.8b | 70 | 78,6 | 88,6 | 4 / 11 | 0,24 |
| granite4:3b | 62 | 83,9 | 82,3 | 6 / 5 | 1,00 |
| qwen3.5:2b | 55 | 81,8 | 100 | 0 / 10 | 0,006 |

- **Controlli.** Nessuna differenza in nessun modello (al massimo 3 coppie discordanti per verso, p_Holm = 1).
- **Differenza nelle differenze (frasi come unità):** System One insieme +37,5 punti [20, 53]; LLM insieme +17,0
  [6, 30]; per modello da +0,9 (granite4:3b, IC [−17, 15]) a +54,2 (d3:2b, [27, 79]).
- **Rispetto a T1-B.** Il risultato degli LLM replica T1-B (+17 [8, 28]). Per i System One T1-B non poteva dire nulla;
  qui l'effetto è il più grande e c'è in tutti e tre. Nei System One una coppia differisce solo per il nome, perché la
  scelta è deterministica.
- **Fattibilità.** Il nome non la cambia: fallite per variante simili in ogni modello.

Fonte: `out/r/r_nome.md`.

#### 9.4.5 R5: schema di go_to_detected_object

- **Per modello.** Pass sulle coppie con risposta, server → enum: granite4:3b 72 → 93 (0 / 6 discordanti, p = 0,031,
  p_Holm = 0,22), qwen3.5:2b 71 → 90 (p_Holm = 0,66), nemotron 38 → 69 (13 coppie), lfm2.5 62 → 74; granite4:350m,
  qwen3.5:0.8b e llama3.2 invariati.
- **Coppie sommate:** +10,7 punti, 14 contro 36 discordanti (p = 0,003), ma questo conto ignora che le coppie sono
  raggruppate per modello.
- **Solo il tool:** +4,9 punti, p = 0,12. L'enum cambia soprattutto l'argomento: con lo schema del server "Go to the
  bag" produce `backpack` 12 volte su 44, con l'enum mai.

Fonte: `out/r/r_nome.md`.

#### 9.4.6 GLMM

Modelli bayesiani a effetti misti (bambi 0.15.0 / PyMC 5.25.1, Bernoulli-logit, prior predefiniti, 4 catene × 2000 +
2000, target_accept 0,95, seed 20261211). Coefficienti in logit; `l2n` = log2 del numero di tool, centrato. Stessi
modelli inclusi dei paragrafi precedenti (regola del §9.3). Convergenza: R-hat ≤ 1,000 e ESS bulk ≥ 1 600 ovunque; divergenze 0 in 9 fit
su 10, 1 su 8 000 in R1-ITT (trascurabile). "R4 solo System One" (3 modelli soltanto) dava 12 divergenze a 0,95: rifatto
a target_accept 0,99, 0 divergenze e stime invariate (new:perc +1,82 in entrambi).

| blocco | termine | media [HDI 95%] | P(> 0) | lettura |
| --- | --- | --- | --- | --- |
| R1 risposte (primario) | s1 | +0,46 [−2,22, +3,27] | 0,64 | nessuna differenza S1 vs LLM, come nel test per permutazione |
| R1 risposte | s1:l2n | −0,87 [−2,90, +1,37] | 0,19 | nessuna prova che S1 e LLM degradino diversamente con più tool |
| R1 fallite = errori (ITT) | s1 | +1,69 [+0,08, +3,16] | 0,98 | contando le fallite, S1 avanti (coerente con p = 0,054) |
| R1 ITT | s1:l2n | −1,15 [−2,69, +0,35] | 0,06 | il vantaggio di S1 tende a ridursi con più tool |
| R3 piano giusto | s1 | −1,68 [−4,47, +1,00] | 0,11 | LLM tendenzialmente meglio, non concluso (come p = 0,14) |
| R3 piano giusto | l2n | −0,57 [−1,07, −0,10] | 0,01 | più tool, meno piani giusti, per entrambi i gruppi |
| R3 solo i tool | s1 / l2n | −1,75 [−4,49, +0,98] / −0,52 [−0,94, −0,07] | 0,10 / 0,01 | stesso quadro |
| R4 tutti | new:perc | +1,73 [+0,94, +2,48] | 1,00 | il nome nuovo aiuta solo sulle frasi di percezione (DiD) |
| R4 solo LLM | new:perc | +1,51 [+0,56, +2,43] | 1,00 | effetto presente negli LLM |
| R4 solo S1 | new:perc | +1,82 [+0,45, +3,11] | 1,00 | e negli S1 (target_accept 0,99, vedi sopra) |
| R4 senza see_look_en | new:perc | +1,50 [+0,75, +2,32] | 1,00 | l'effetto non dipende dalla frase con "look around" |
| R5 tool + argomento | enum | +0,89 [+0,06, +1,77] | 0,98 | l'enum aiuta in media, coerente con +10,7 punti sulle coppie |
| R5 solo il tool | enum | +0,50 [−0,16, +1,12] | 0,94 | sulla sola scelta del tool l'effetto è incerto |

In sintesi il GLMM conferma le analisi frequentiste: R1 alla pari sulle risposte e S1 avanti contando le fallite; R3
non concluso tra i gruppi ma con un chiaro calo all'aumentare dei tool; R4 effetto del nome solo sulla percezione,
robusto per gruppo e senza la frase "look around"; R5 effetto medio dell'enum che sta soprattutto nell'argomento.
Le deviazioni standard tra modelli (1|model_sigma 0,8-2,4) sono grandi: la variabilità tra singoli modelli pesa più
della differenza tra gruppi.

Fonte: `out/r/r_glmm.md` (tabelle complete).

### 9.5 Fattibilità dei modelli: cosa vuol dire "non entra"

- **Come è successo.** tev1:4b, d1-omni e kev hanno avuto il 100% di fallite in ogni blocco; phi4-mini e qwen3.5:4b tra
  il 48% e il 100%, sempre con l'interruttore. Tutte le fallite coincidono con un SIGTERM di earlyoom a `llama-server`.
  Con la ZED accesa restano circa 5 GB di memoria all'inizio di un blocco, ma durante il blocco scendono sotto la
  soglia di earlyoom.
- **Disposizione in GPU.** tev1:4b e qwen3.5:4b non sono mai interamente in GPU (25-30 layer su 34; 28-32 su 33).
  phi4-mini lo è solo nel 16% dei caricamenti, d1:3b e d3:2b mai (27/31 e 22-24/25), eppure questi ultimi due non
  falliscono.
- **Cosa è cambiato da T1 (26-27/11).** Due cose: Ollama è passato da 0.40.6 a 0.40.9, l'aggiornamento necessario per
  d3, e earlyoom ora sceglie per primo `llama-server` (decisione del 02/12).
- **Cosa dicono i dati di T1.**
  - In T1-A+ tev1:4b (0 fallite su 120) e d1-omni (0 su 120) hanno risposto con la ZED accesa per tutto il run.
  - In T1-B tev1:4b ha fallito 102 volte su 168 a ZED accesa, e d1:3b 168 su 168, mentre ora d1:3b non fallisce mai.
- **Conclusione.** La fattibilità di questi modelli è al limite e dipende dalla versione di Ollama e dalla politica di
  earlyoom, non solo dal modello. Con questi dati non si può dire quale delle due cause pesi di più.
- **Per il paper.** "Con la ZED accesa, Ollama 0.40.9 e earlyoom che protegge la camera, tev1:4b, d1-omni e kev non
  rispondono"; non "non entrano sul Jetson".

### 9.6 Limiti

- **Pochi System One.** 3 contro 5-7 LLM: le permutazioni hanno p minimo 0,018 (R1, R3, R4) e 0,0083 (R2). In R1 e R3
  le differenze non raggiungono la significatività anche quando sono grandi (R3: −28,5 punti, p = 0,14).
- **Coppie con la stessa base.** d3:2b e qwen3.5:2b hanno la stessa base e la stessa quantizzazione: è la coppia più
  pulita del confronto. d3:2b batte qwen3.5:2b in R2 (100 contro 72,7) e in R1 (100 contro 97,2), e perde in R3 (67,5
  contro 87,1).
- **Riavvio pulito.** Gli item 07-14 sono ripartiti senza riavvio. La memoria all'inizio dei blocchi e la quota di
  fallite non sono peggiori (LLM inclusi: 8,4% di fallite senza riavvio contro 14,4% con il riavvio), ma il confronto è
  confuso con i modelli.
- **Ripetibilità.** Le 10 richieste identiche non sono state eseguite; la coerenza misurata in R2 mescola il rumore del
  modello con l'effetto dell'ordine dei tool.
- **Tempo.** Per gli LLM il tempo di decisione è un limite inferiore della latenza di NCA (la risposta testuale non è
  contata).
- **nemotron, R3.** Il tentativo valido è quello del 09/12 e il suo journal non c'è: le 54 fallite di quel blocco non
  hanno una causa verificata.
