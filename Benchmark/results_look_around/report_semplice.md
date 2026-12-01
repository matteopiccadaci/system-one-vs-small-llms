# Report semplificato dei benchmark

850 richieste, 9 modelli: tev1:0.8b-bf16, tev1:4b-q4_K_M, granite4:350m, granite4:3b, lfm2.5-thinking:1.2b-bf16, nemotron-3-nano:4b-q4_K_M, qwen3.5:0.8b-bf16, qwen3.5:2b-q8_0, qwen3.5:4b-q4_K_M. Le definizioni di tool set e tipi di query sono prima della tabella finale.

## Tool choice and decision time (scelta del tool e tempo di decisione)

Ogni *richiesta* è una frase data al modello, che deve scegliere il tool giusto tra un elenco. La tabella riunisce tutte le richieste di un tipo di query, qualunque fosse la lunghezza dell'elenco (il dettaglio per elenco è nella tabella finale). Il *tempo di decisione* è il tempo per scegliere il tool e i suoi argomenti, senza eseguire il tool né scrivere la risposta: la stessa misura per System One e per gli LLM. *Scelta giusta* e tempo sono calcolati sulle richieste a cui il modello ha risposto: una richiesta *fallita* (Ollama si è bloccato o non ha risposto in tempo) non è una scelta sbagliata ed è contata a parte.

| Modello | Tipo di query | Richieste | Scelta giusta | Tempo di decisione medio (s) | Richieste fallite |
| --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | medium | 50 | 78,0 % | 0,90 | 0 |
| tev1:0.8b-bf16 | ext | 50 | 96,0 % | 0,80 | 0 |
| tev1:4b-q4_K_M | medium | 50 | 96,0 % | 3,53 | 0 |
| tev1:4b-q4_K_M | ext | 50 | 100,0 % | 3,14 | 0 |
| granite4:350m | medium | 50 | 14,0 % | 1,27 | 0 |
| granite4:350m | ext | 50 | 98,0 % | 1,33 | 0 |
| granite4:3b | medium | 50 | 93,3 % | 5,60 | 5 |
| granite4:3b | ext | 50 | 100,0 % | 5,66 | 7 |
| lfm2.5-thinking:1.2b-bf16 | medium | 50 | 16,3 % | 18,79 | 1 |
| lfm2.5-thinking:1.2b-bf16 | ext | 50 | 77,6 % | 16,73 | 1 |
| nemotron-3-nano:4b-q4_K_M | medium | 50 | 97,7 % | 10,64 | 6 |
| nemotron-3-nano:4b-q4_K_M | ext | 50 | 100,0 % | 14,73 | 10 |
| qwen3.5:0.8b-bf16 | medium | 50 | 85,1 % | 12,50 | 3 |
| qwen3.5:0.8b-bf16 | ext | 50 | 100,0 % | 8,38 | 3 |
| qwen3.5:2b-q8_0 | medium | 50 | 90,5 % | 10,93 | 8 |
| qwen3.5:2b-q8_0 | ext | 50 | 100,0 % | 7,88 | 9 |
| qwen3.5:4b-q4_K_M | ext | 50 | 100,0 % | 18,83 | 37 |

## Tools chosen (errori più frequenti)

Per ogni modello, gli errori che si ripetono (al massimo 5, almeno 2 volte): il tool che *doveva* scegliere, quello che ha scelto, quante volte, la quota sulle richieste del modello e le query in cui capita più spesso. Gli errori isolati sono sommati in «altri errori». «(nessun tool)» vuol dire che il modello ha deciso che nessun tool serve, oppure che nessuno era previsto. Le richieste fallite non sono errori di scelta: sono fuori da questa tabella (la quota è sulle richieste a cui il modello ha risposto) e sono contate nella prima.

| Modello | Doveva scegliere | Ha scelto | Volte | Quota | Query più colpite |
| --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | look_around | (nessun tool) | 5 | 5,0 % | medium |
| tev1:0.8b-bf16 | altri errori | (sparsi) | 8 | 8,0 % | – |
| tev1:4b-q4_K_M | look_around | (nessun tool) | 2 | 2,0 % | medium |
| granite4:350m | look_around | get_node_details | 13 | 13,0 % | medium |
| granite4:350m | look_around | get_nodes | 7 | 7,0 % | medium, see_en |
| granite4:350m | look_around | get_message_details | 6 | 6,0 % | medium |
| granite4:350m | look_around | (nessun tool) | 6 | 6,0 % | medium |
| granite4:350m | look_around | get_services | 5 | 5,0 % | medium |
| granite4:350m | altri errori | (sparsi) | 7 | 7,0 % | – |
| granite4:3b | look_around | (nessun tool) | 3 | 3,4 % | medium |
| lfm2.5-thinking:1.2b-bf16 | look_around | (nessun tool) | 49 | 50,0 % | medium, see_en |
| lfm2.5-thinking:1.2b-bf16 | look_around | get_nodes | 2 | 2,0 % | medium |
| lfm2.5-thinking:1.2b-bf16 | altri errori | (sparsi) | 1 | 1,0 % | – |
| nemotron-3-nano:4b-q4_K_M | altri errori | (sparsi) | 1 | 1,2 % | – |
| qwen3.5:0.8b-bf16 | look_around | (nessun tool) | 4 | 4,3 % | medium |
| qwen3.5:0.8b-bf16 | altri errori | (sparsi) | 3 | 3,2 % | – |
| qwen3.5:2b-q8_0 | look_around | (nessun tool) | 2 | 2,4 % | medium |
| qwen3.5:2b-q8_0 | altri errori | (sparsi) | 2 | 2,4 % | – |
| qwen3.5:4b-q4_K_M | – | nessun errore | 0 | 0 % | – |

## Board load (carico della scheda, rispetto al riposo)

| Modello | Richieste | RAM (MB): riposo → carico | CPU (%): riposo → carico | Potenza (W): riposo → carico | Energia per richiesta (J) | …di cui oltre il riposo (J) | Temp. max (°C) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | 100 | 3714 → 5179 (max 5218) | 36,7 → 39,3 | 6,22 → 8,97 | 8,2 | 2,9 | 66,2 |
| tev1:4b-q4_K_M | 100 | 5150 → 6329 (max 6987) | 39,5 → 26,4 | 6,70 → 8,70 | 29,8 | 8,6 | 71,1 |
| granite4:350m | 100 | 2750 → 5479 (max 7013) | 40,0 → 46,1 | 6,57 → 10,30 | 13,8 | 5,2 | 68,0 |
| granite4:3b | 100 | 4750 → 6252 (max 7162) | 38,2 → 38,6 | 6,51 → 12,42 | 78,9 | 43,2 | 74,5 |
| lfm2.5-thinking:1.2b-bf16 | 100 | 4598 → 6585 (max 7403) | 37,6 → 55,3 | 6,59 → 18,74 | 341,7 | 225,5 | 77,9 |
| nemotron-3-nano:4b-q4_K_M | 100 | 5161 → 6021 (max 7395) | 38,5 → 31,8 | 6,60 → 13,40 | 204,5 | 120,3 | 75,5 |
| qwen3.5:0.8b-bf16 | 100 | 4485 → 6155 (max 6918) | 23,6 → 35,3 | 4,16 → 12,01 | 136,5 | 93,6 | 74,8 |
| qwen3.5:2b-q8_0 | 100 | 4953 → 6464 (max 6946) | 23,5 → 32,6 | 4,18 → 11,41 | 139,4 | 99,9 | 74,6 |
| qwen3.5:4b-q4_K_M | 50 | 3476 → 5917 (max 7178) | 44,3 → 45,9 | 7,20 → 8,18 | 215,0 | 87,9 | 68,1 |

*Riposo* = la scheda ferma, misurata per 30 secondi all'inizio di ogni run: cambia da un run all'altro, quindi i confronti tra modelli sono indicativi. L'energia è la potenza media dell'intera scheda × il tempo di decisione, non solo quella del modello; le richieste fallite e quelle subito dopo (con il ricaricamento del modello) non hanno energia. Sulle richieste più brevi di ~2 s si hanno 1-2 campioni e il valore è poco affidabile.

## Come leggere le tabelle

Il robot offre al modello un elenco di *tool* (strumenti), fino a 36. Per vedere se un elenco lungo confonde il modello, ogni domanda viene provata con elenchi via via più lunghi, ciascuno contenuto nel successivo. Il **tool set** dice quale:

- **L1** (+5 tool): i tool del robot (vedere con la ZED, andare verso un oggetto, fermarsi, muoversi, leggere la batteria) e quelli che la domanda richiede.
- **L2** (+5 tool): in più la lettura di topic, nodi, servizi, azioni e della versione di ROS.
- **L3** (+8 tool): in più i tool di dettaglio su topic, nodi, servizi e azioni.
- **L4** (+7 tool): in più la sottoscrizione ai messaggi e i tool che comandano il robot o ne cambiano lo stato (pubblicare messaggi, chiamare servizi, mandare o annullare azioni).
- **all** (L5): tutti i tool del server, 36 in tutto.

Il numero di tool di un livello dipende dal tipo di query (ad esempio L1 ne ha 5-6 per simple/medium/hard e 10 per ext), perché in ogni elenco deve esserci il tool giusto per quelle domande: nelle tabelle è scritto tra parentesi.

**Tipi di query**

- **simple**: «Which are the available topics?» (giusto: `get_topics`).
- **medium**: «What do you see?» (giusto: `look_around`).
- **hard**: «Go towards the bag.» (giusto: `go_to_detected_object` con l'argomento «bag»).
- **ext**: 1 frasi diverse (topic, nodi, servizi, azioni, batteria, vedere, andare, fermarsi, muoversi, versione di ROS) e alcune a cui nessun tool deve rispondere.

**Colonne**: *scelta giusta* (`pass_percentage`) è la quota di richieste in cui il modello ha scelto un tool accettabile e, dove richiesto, l'argomento giusto (per le domande senza tool: nessun tool); *tempo di decisione* (`decision_ms_mean`) è il tempo medio per scegliere il tool e i suoi argomenti, in millisecondi, senza l'esecuzione del tool, senza le richieste fallite e senza quelle subito dopo una fallita (Ollama vi ricarica il modello e il tempo di caricamento non è registrato); *token di input* (`input_tokens_mean`) è la lunghezza media del testo dato al modello: cresce con il numero di tool; *n* sono le richieste a cui il modello ha risposto, *failed* quelle fallite (escluse da tutte le altre colonne).

## Tabella finale: tipo di query e tool set, per modello

### tev1:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 70,0 | 355 | 420 | 10 | 0 |
| medium | L2 (10 tool) | 100,0 | 478 | 589 | 10 | 0 |
| medium | L3 (18 tool) | 100,0 | 674 | 949 | 10 | 0 |
| medium | L4 (25 tool) | 80,0 | 1065 | 1728 | 10 | 0 |
| medium | all (36 tool) | 40,0 | 1938 | 3473 | 10 | 0 |
| ext | L1 (5 tool) | 100,0 | 371 | 423 | 10 | 0 |
| ext | L2 (10 tool) | 100,0 | 483 | 592 | 10 | 0 |
| ext | L3 (18 tool) | 100,0 | 674 | 952 | 10 | 0 |
| ext | L4 (25 tool) | 100,0 | 1073 | 1731 | 10 | 0 |
| ext | all (36 tool) | 80,0 | 1407 | 2407 | 10 | 0 |

### tev1:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 100,0 | 1003 | 420 | 10 | 0 |
| medium | L2 (10 tool) | 100,0 | 1315 | 589 | 10 | 0 |
| medium | L3 (18 tool) | 100,0 | 2044 | 949 | 10 | 0 |
| medium | L4 (25 tool) | 90,0 | 3614 | 1728 | 10 | 0 |
| medium | all (36 tool) | 90,0 | 9655 | 2404 | 10 | 0 |
| ext | L1 (5 tool) | 100,0 | 1206 | 423 | 10 | 0 |
| ext | L2 (10 tool) | 100,0 | 1615 | 592 | 10 | 0 |
| ext | L3 (18 tool) | 100,0 | 2496 | 952 | 10 | 0 |
| ext | L4 (25 tool) | 100,0 | 4385 | 1731 | 10 | 0 |
| ext | all (36 tool) | 100,0 | 5974 | 2407 | 10 | 0 |

### granite4:350m

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 50,0 | 934 | 783 | 10 | 0 |
| medium | L2 (10 tool) | 0,0 | 908 | 991 | 10 | 0 |
| medium | L3 (18 tool) | 20,0 | 1223 | 1638 | 10 | 0 |
| medium | L4 (25 tool) | 0,0 | 1521 | 3270 | 10 | 0 |
| medium | all (36 tool) | 0,0 | 1782 | 4453 | 10 | 0 |
| ext | L1 (5 tool) | 100,0 | 921 | 786 | 10 | 0 |
| ext | L2 (10 tool) | 90,0 | 991 | 994 | 10 | 0 |
| ext | L3 (18 tool) | 100,0 | 1330 | 1615 | 10 | 0 |
| ext | L4 (25 tool) | 100,0 | 1558 | 3256 | 10 | 0 |
| ext | all (36 tool) | 100,0 | 1857 | 4421 | 10 | 0 |

### granite4:3b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 100,0 | 3132 | 783 | 9 | 1 |
| medium | L2 (10 tool) | 100,0 | 3733 | 991 | 9 | 1 |
| medium | L3 (18 tool) | 100,0 | 4202 | 1612 | 8 | 2 |
| medium | L4 (25 tool) | 100,0 | 6952 | 3253 | 9 | 1 |
| medium | all (36 tool) | 70,0 | 9729 | 4418 | 10 | 0 |
| ext | L1 (5 tool) | 100,0 | 2942 | 786 | 7 | 3 |
| ext | L2 (10 tool) | 100,0 | 3677 | 994 | 9 | 1 |
| ext | L3 (18 tool) | 100,0 | 4079 | 1615 | 9 | 1 |
| ext | L4 (25 tool) | 100,0 | 6976 | 3256 | 8 | 2 |
| ext | all (36 tool) | 100,0 | 9524 | 4421 | 10 | 0 |

### lfm2.5-thinking:1.2b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 0,0 | 30553 | 798 | 10 | 0 |
| medium | L2 (10 tool) | 0,0 | 14548 | 1021 | 10 | 0 |
| medium | L3 (18 tool) | 0,0 | 15600 | 1753 | 9 | 1 |
| medium | L4 (25 tool) | 40,0 | 15298 | 3855 | 10 | 0 |
| medium | all (36 tool) | 40,0 | 17502 | 5213 | 10 | 0 |
| ext | L1 (5 tool) | 100,0 | 11221 | 801 | 10 | 0 |
| ext | L2 (10 tool) | 50,0 | 19656 | 1024 | 10 | 0 |
| ext | L3 (18 tool) | 60,0 | 16833 | 1756 | 10 | 0 |
| ext | L4 (25 tool) | 90,0 | 18961 | 3858 | 10 | 0 |
| ext | all (36 tool) | 88,9 | 17012 | 5216 | 9 | 1 |

### nemotron-3-nano:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 88,9 | 6561 | 1231 | 9 | 1 |
| medium | L2 (10 tool) | 100,0 | 7106 | 1483 | 10 | 0 |
| medium | L3 (18 tool) | 100,0 | 8607 | 2465 | 9 | 1 |
| medium | L4 (25 tool) | 100,0 | 13556 | 5149 | 8 | 2 |
| medium | all (36 tool) | 100,0 | 18181 | 6938 | 8 | 2 |
| ext | L1 (5 tool) | 100,0 | 10528 | 1234 | 8 | 2 |
| ext | L2 (10 tool) | 100,0 | 7972 | 1486 | 7 | 3 |
| ext | L3 (18 tool) | 100,0 | 11562 | 2468 | 8 | 2 |
| ext | L4 (25 tool) | 100,0 | 16567 | 5152 | 9 | 1 |
| ext | all (36 tool) | 100,0 | 26774 | 6941 | 8 | 2 |

### qwen3.5:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 100,0 | 8691 | 978 | 10 | 0 |
| medium | L2 (10 tool) | 100,0 | 13302 | 1237 | 8 | 2 |
| medium | L3 (18 tool) | 90,0 | 10289 | 1994 | 10 | 0 |
| medium | L4 (25 tool) | 70,0 | 15092 | 3892 | 10 | 0 |
| medium | all (36 tool) | 66,7 | 14509 | 5292 | 9 | 1 |
| ext | L1 (5 tool) | 100,0 | 8091 | 981 | 10 | 0 |
| ext | L2 (10 tool) | 100,0 | 9106 | 1240 | 10 | 0 |
| ext | L3 (18 tool) | 100,0 | 8100 | 1997 | 10 | 0 |
| ext | L4 (25 tool) | 100,0 | 7941 | 3895 | 7 | 3 |
| ext | all (36 tool) | 100,0 | 8646 | 5295 | 10 | 0 |

### qwen3.5:2b-q8_0

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| medium | L1 (5 tool) | 100,0 | 5294 | 978 | 9 | 1 |
| medium | L2 (10 tool) | 57,1 | 14878 | 1237 | 7 | 3 |
| medium | L3 (18 tool) | 100,0 | 10690 | 1994 | 10 | 0 |
| medium | L4 (25 tool) | 100,0 | 10707 | 3892 | 7 | 3 |
| medium | all (36 tool) | 88,9 | 13465 | 5292 | 9 | 1 |
| ext | L1 (5 tool) | 100,0 | 7213 | 981 | 9 | 1 |
| ext | L2 (10 tool) | 100,0 | 6989 | 1240 | 9 | 1 |
| ext | L3 (18 tool) | 100,0 | 7608 | 1997 | 6 | 4 |
| ext | L4 (25 tool) | 100,0 | 9265 | 3895 | 9 | 1 |
| ext | all (36 tool) | 100,0 | 8986 | 5295 | 8 | 2 |

### qwen3.5:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| ext | L1 (5 tool) | 100,0 | 9137 | 981 | 1 | 9 |
| ext | L2 (10 tool) | 100,0 | 18353 | 1240 | 3 | 7 |
| ext | L3 (18 tool) | 100,0 | 17213 | 1997 | 3 | 7 |
| ext | L4 (25 tool) | 100,0 | 23843 | 3895 | 4 | 6 |
| ext | all (36 tool) | 100,0 | 19715 | 5295 | 2 | 8 |
