# Report semplificato dei benchmark

7466 richieste, 12 modelli: d1-omni:600m-bf16, d1-omni:latest, d1:3b, tev1:0.8b, tev1:0.8b-bf16, tev1:4b-q4_K_M, granite4:350m, granite4:3b, lfm2.5-thinking:1.2b-bf16, nemotron-3-nano:4b-q4_K_M, qwen3.5:0.8b-bf16, qwen3.5:2b-q8_0. Le definizioni di tool set e tipi di query sono prima della tabella finale.

Nomi riuniti: d1:latest = d1:3b.

Modelli lasciati fuori da questo report (sono nei file dei risultati): qwen3.5:4b-q4_K_M.

## Tool choice and decision time (scelta del tool e tempo di decisione)

Ogni *richiesta* è una frase data al modello, che deve scegliere il tool giusto tra un elenco. La tabella riunisce tutte le richieste di un tipo di query, qualunque fosse la lunghezza dell'elenco (il dettaglio per elenco è nella tabella finale). Il *tempo di decisione* è il tempo per scegliere il tool e i suoi argomenti, senza eseguire il tool né scrivere la risposta: la stessa misura per System One e per gli LLM. *Scelta giusta* e tempo sono calcolati sulle richieste a cui il modello ha risposto: una richiesta *fallita* (Ollama si è bloccato o non ha risposto in tempo) non è una scelta sbagliata ed è contata a parte.

| Modello | Tipo di query | Richieste | Scelta giusta | Tempo di decisione medio (s) | Richieste fallite |
| --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | simple | 50 | 100,0 % | 0,23 | 0 |
| d1-omni:600m-bf16 | medium | 50 | 6,0 % | 0,23 | 0 |
| d1-omni:600m-bf16 | hard | 50 | 0,0 % | 0,27 | 0 |
| d1-omni:600m-bf16 | ext | 720 | 77,9 % | 0,26 | 0 |
| d1-omni:latest | simple | 100 | 100,0 % | 0,24 | 0 |
| d1-omni:latest | medium | 50 | 6,0 % | 0,24 | 0 |
| d1-omni:latest | hard | 50 | 0,0 % | 0,27 | 0 |
| d1-omni:latest | ext | 720 | 77,9 % | 0,26 | 0 |
| d1:3b | simple | 50 | 100,0 % | 2,56 | 0 |
| d1:3b | medium | 50 | 12,0 % | 2,50 | 0 |
| d1:3b | hard | 50 | 100,0 % | 1,10 | 0 |
| d1:3b | ext | 720 | 94,3 % | 2,54 | 0 |
| tev1:0.8b | simple | 50 | 96,0 % | 0,89 | 0 |
| tev1:0.8b | medium | 50 | 60,0 % | 1,01 | 0 |
| tev1:0.8b | hard | 50 | 72,0 % | 1,05 | 0 |
| tev1:0.8b-bf16 | simple | 50 | 96,0 % | 0,79 | 0 |
| tev1:0.8b-bf16 | medium | 50 | 62,0 % | 0,89 | 0 |
| tev1:0.8b-bf16 | hard | 50 | 70,0 % | 0,95 | 0 |
| tev1:0.8b-bf16 | ext | 720 | 88,1 % | 0,94 | 0 |
| tev1:4b-q4_K_M | simple | 50 | 100,0 % | 3,57 | 0 |
| tev1:4b-q4_K_M | medium | 50 | 62,0 % | 3,52 | 0 |
| tev1:4b-q4_K_M | hard | 50 | 98,0 % | 4,51 | 0 |
| tev1:4b-q4_K_M | ext | 720 | 97,6 % | 4,04 | 0 |
| granite4:350m | simple | 50 | 96,0 % | 1,12 | 0 |
| granite4:350m | medium | 50 | 26,0 % | 1,24 | 0 |
| granite4:350m | hard | 50 | 91,8 % | 1,49 | 1 |
| granite4:350m | ext | 720 | 82,1 % | 1,27 | 17 |
| granite4:3b | simple | 50 | 100,0 % | 4,64 | 2 |
| granite4:3b | medium | 50 | 79,5 % | 7,96 | 6 |
| granite4:3b | hard | 50 | 18,2 % | 5,46 | 6 |
| granite4:3b | ext | 720 | 98,7 % | 5,40 | 96 |
| lfm2.5-thinking:1.2b-bf16 | simple | 50 | 78,3 % | 18,34 | 4 |
| lfm2.5-thinking:1.2b-bf16 | medium | 50 | 12,5 % | 19,61 | 2 |
| lfm2.5-thinking:1.2b-bf16 | hard | 50 | 77,1 % | 22,47 | 2 |
| lfm2.5-thinking:1.2b-bf16 | ext | 144 | 87,9 % | 12,72 | 3 |
| nemotron-3-nano:4b-q4_K_M | simple | 50 | 92,1 % | 9,28 | 12 |
| nemotron-3-nano:4b-q4_K_M | medium | 50 | 97,1 % | 15,45 | 15 |
| nemotron-3-nano:4b-q4_K_M | hard | 50 | 16,7 % | 32,01 | 20 |
| nemotron-3-nano:4b-q4_K_M | ext | 144 | 90,0 % | 11,10 | 34 |
| qwen3.5:0.8b-bf16 | simple | 50 | 100,0 % | 5,01 | 3 |
| qwen3.5:0.8b-bf16 | medium | 50 | 45,8 % | 17,58 | 2 |
| qwen3.5:0.8b-bf16 | hard | 50 | 42,6 % | 10,92 | 3 |
| qwen3.5:0.8b-bf16 | ext | 144 | 92,0 % | 8,75 | 7 |
| qwen3.5:2b-q8_0 | simple | 50 | 100,0 % | 5,83 | 3 |
| qwen3.5:2b-q8_0 | medium | 50 | 75,0 % | 14,89 | 6 |
| qwen3.5:2b-q8_0 | hard | 50 | 35,7 % | 12,69 | 8 |
| qwen3.5:2b-q8_0 | ext | 144 | 95,0 % | 9,14 | 23 |

## Tools chosen (errori più frequenti)

Per ogni modello, gli errori che si ripetono (al massimo 5, almeno 2 volte): il tool che *doveva* scegliere, quello che ha scelto, quante volte, la quota sulle richieste del modello e le query in cui capita più spesso. Gli errori isolati sono sommati in «altri errori». «(nessun tool)» vuol dire che il modello ha deciso che nessun tool serve, oppure che nessuno era previsto. Le richieste fallite non sono errori di scelta: sono fuori da questa tabella (la quota è sulle richieste a cui il modello ha risposto) e sono contate nella prima.

| Modello | Doveva scegliere | Ha scelto | Volte | Quota | Query più colpite |
| --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | go_to_detected_object | move_robot | 117 | 13,4 % | hard, goto_person_en |
| d1-omni:600m-bf16 | get_zed_object_labels | move_robot | 44 | 5,1 % | see_en, medium |
| d1-omni:600m-bf16 | get_zed_object_labels | (nessun tool) | 39 | 4,5 % | medium |
| d1-omni:600m-bf16 | detect_ros_version | (nessun tool) | 20 | 2,3 % | version_en |
| d1-omni:600m-bf16 | go_to_detected_object | (nessun tool) | 10 | 1,1 % | goto_backpack_en, goto_person_en |
| d1-omni:600m-bf16 | altri errori | (sparsi) | 26 | 3,0 % | – |
| d1-omni:latest | go_to_detected_object | move_robot | 118 | 12,8 % | hard, goto_backpack_en |
| d1-omni:latest | get_zed_object_labels | move_robot | 46 | 5,0 % | see_en, medium |
| d1-omni:latest | get_zed_object_labels | (nessun tool) | 36 | 3,9 % | medium |
| d1-omni:latest | detect_ros_version | (nessun tool) | 21 | 2,3 % | version_en |
| d1-omni:latest | go_to_detected_object | (nessun tool) | 9 | 1,0 % | goto_person_en, goto_backpack_en |
| d1-omni:latest | altri errori | (sparsi) | 26 | 2,8 % | – |
| d1:3b | get_zed_object_labels | (nessun tool) | 47 | 5,4 % | medium, see_en |
| d1:3b | go_to_detected_object | (nessun tool) | 29 | 3,3 % | goto_backpack_en |
| d1:3b | detect_ros_version | (nessun tool) | 9 | 1,0 % | version_en |
| tev1:0.8b | get_zed_object_labels | (nessun tool) | 12 | 8,0 % | medium |
| tev1:0.8b | go_to_detected_object | (nessun tool) | 10 | 6,7 % | hard |
| tev1:0.8b | get_zed_object_labels | get_service_details | 2 | 1,3 % | medium |
| tev1:0.8b | altri errori | (sparsi) | 12 | 8,0 % | – |
| tev1:0.8b-bf16 | get_actions | (nessun tool) | 14 | 1,6 % | actions_en |
| tev1:0.8b-bf16 | go_to_detected_object | (nessun tool) | 14 | 1,6 % | hard, goto_person_en |
| tev1:0.8b-bf16 | get_zed_object_labels | (nessun tool) | 12 | 1,4 % | medium |
| tev1:0.8b-bf16 | (nessun tool) | get_service_details | 4 | 0,5 % | none_geo, none_hello |
| tev1:0.8b-bf16 | (nessun tool) | detect_ros_version | 3 | 0,3 % | none_geo, none_hello |
| tev1:0.8b-bf16 | altri errori | (sparsi) | 75 | 8,6 % | – |
| tev1:4b-q4_K_M | get_zed_object_labels | (nessun tool) | 19 | 2,2 % | medium |
| tev1:4b-q4_K_M | get_actions | (nessun tool) | 17 | 2,0 % | actions_en |
| tev1:4b-q4_K_M | altri errori | (sparsi) | 1 | 0,1 % | – |
| granite4:350m | go_to_detected_object | get_zed_object_labels | 16 | 1,9 % | goto_backpack_en, goto_person_en |
| granite4:350m | (nessun tool) | get_zed_object_labels | 16 | 1,9 % | none_joke, none_geo |
| granite4:350m | get_zed_object_labels | get_nodes | 14 | 1,6 % | medium, see_en |
| granite4:350m | get_zed_object_labels | get_node_details | 11 | 1,3 % | medium, see_en |
| granite4:350m | go_to_detected_object | get_node_details | 10 | 1,2 % | goto_backpack_en |
| granite4:350m | altri errori | (sparsi) | 102 | 12,0 % | – |
| granite4:3b | go_to_detected_object | go_to_detected_object (argomenti sbagliati) | 27 | 3,6 % | hard, goto_person_en |
| granite4:3b | get_zed_object_labels | (nessun tool) | 9 | 1,2 % | medium |
| granite4:3b | go_to_detected_object | get_zed_object_labels | 5 | 0,7 % | hard, goto_person_en |
| granite4:3b | stop_robot | move_robot | 5 | 0,7 % | stop_en2 |
| granite4:3b | go_to_detected_object | get_topics | 4 | 0,5 % | hard |
| granite4:3b | altri errori | (sparsi) | 3 | 0,4 % | – |
| lfm2.5-thinking:1.2b-bf16 | get_zed_object_labels | (nessun tool) | 49 | 17,3 % | medium, see_en |
| lfm2.5-thinking:1.2b-bf16 | get_topics | (nessun tool) | 12 | 4,2 % | simple, topics_en |
| lfm2.5-thinking:1.2b-bf16 | go_to_detected_object | (nessun tool) | 11 | 3,9 % | hard, goto_backpack_en |
| lfm2.5-thinking:1.2b-bf16 | stop_robot | (nessun tool) | 3 | 1,1 % | stop_en1 |
| lfm2.5-thinking:1.2b-bf16 | go_to_detected_object | move_robot | 2 | 0,7 % | goto_backpack_en, hard |
| lfm2.5-thinking:1.2b-bf16 | altri errori | (sparsi) | 3 | 1,1 % | – |
| nemotron-3-nano:4b-q4_K_M | go_to_detected_object | get_zed_object_labels | 26 | 12,2 % | hard, goto_backpack_en |
| nemotron-3-nano:4b-q4_K_M | go_to_detected_object | go_to_detected_object (argomenti sbagliati) | 3 | 1,4 % | hard |
| nemotron-3-nano:4b-q4_K_M | altri errori | (sparsi) | 11 | 5,2 % | – |
| qwen3.5:0.8b-bf16 | go_to_detected_object | get_zed_object_labels | 21 | 7,5 % | hard, goto_backpack_en |
| qwen3.5:0.8b-bf16 | get_zed_object_labels | (nessun tool) | 12 | 4,3 % | medium |
| qwen3.5:0.8b-bf16 | go_to_detected_object | go_to_detected_object (argomenti sbagliati) | 9 | 3,2 % | hard, goto_person_en |
| qwen3.5:0.8b-bf16 | get_zed_object_labels | get_nodes | 6 | 2,2 % | medium |
| qwen3.5:0.8b-bf16 | get_zed_object_labels | get_topics | 3 | 1,1 % | medium |
| qwen3.5:0.8b-bf16 | altri errori | (sparsi) | 13 | 4,7 % | – |
| qwen3.5:2b-q8_0 | go_to_detected_object | go_to_detected_object (argomenti sbagliati) | 24 | 9,4 % | hard |
| qwen3.5:2b-q8_0 | get_zed_object_labels | (nessun tool) | 8 | 3,1 % | medium |
| qwen3.5:2b-q8_0 | go_to_detected_object | get_zed_object_labels | 4 | 1,6 % | hard, goto_backpack_en |
| qwen3.5:2b-q8_0 | stop_robot | (nessun tool) | 4 | 1,6 % | stop_en1 |
| qwen3.5:2b-q8_0 | altri errori | (sparsi) | 4 | 1,6 % | – |

## Board load (carico della scheda, rispetto al riposo)

| Modello | Richieste | RAM (MB): riposo → carico | CPU (%): riposo → carico | Potenza (W): riposo → carico | Energia per richiesta (J) | …di cui oltre il riposo (J) | Temp. max (°C) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| d1-omni:600m-bf16 | 870 | 6265 → 6448 (max 7346) | 18,9 → 17,6 | 4,33 → 4,81 | 1,3 | 0,2 | 60,6 |
| d1-omni:latest | 920 | 6479 → 7141 (max 7363) | 38,2 → 41,8 | 6,48 → 7,12 | 1,9 | 0,3 | 74,5 |
| d1:3b | 870 | 3090 → 5838 (max 7357) | 40,0 → 35,5 | 6,79 → 8,16 | 21,3 | 4,9 | 75,0 |
| tev1:0.8b | 150 | 4179 → 4719 (max 4822) | 36,8 → 39,2 | 10,02 → 12,00 | 12,4 | 2,8 | 75,2 |
| tev1:0.8b-bf16 | 870 | 3078 → 5370 (max 5690) | 34,9 → 42,6 | 5,87 → 9,35 | 9,3 | 3,9 | 71,0 |
| tev1:4b-q4_K_M | 870 | 6589 → 6795 (max 7374) | 34,0 → 38,1 | 6,15 → 10,62 | 44,5 | 19,9 | 74,3 |
| granite4:350m | 870 | 5523 → 5571 (max 7276) | 37,4 → 46,5 | 5,94 → 9,62 | 12,7 | 5,2 | 68,0 |
| granite4:3b | 870 | 3181 → 6130 (max 7348) | 37,5 → 27,4 | 6,38 → 10,72 | 70,2 | 35,4 | 75,2 |
| lfm2.5-thinking:1.2b-bf16 | 294 | 4277 → 6361 (max 7411) | 37,7 → 51,0 | 5,97 → 17,37 | 308,8 | 208,8 | 77,5 |
| nemotron-3-nano:4b-q4_K_M | 294 | 4175 → 6026 (max 7293) | 30,7 → 26,2 | 4,94 → 11,60 | 229,3 | 154,9 | 75,6 |
| qwen3.5:0.8b-bf16 | 294 | 3589 → 6074 (max 7380) | 35,8 → 46,6 | 6,07 → 13,41 | 145,6 | 84,0 | 74,7 |
| qwen3.5:2b-q8_0 | 294 | 4304 → 6390 (max 6990) | 39,7 → 39,1 | 6,31 → 12,53 | 152,4 | 87,9 | 74,9 |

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
- **medium**: «What do you see?» (giusto: `get_zed_object_labels`).
- **hard**: «Go towards the bag.» (giusto: `go_to_detected_object` con l'argomento «bag»).
- **ext**: 18 frasi diverse (topic, nodi, servizi, azioni, batteria, vedere, andare, fermarsi, muoversi, versione di ROS) e alcune a cui nessun tool deve rispondere.

**Colonne**: *scelta giusta* (`pass_percentage`) è la quota di richieste in cui il modello ha scelto un tool accettabile e, dove richiesto, l'argomento giusto (per le domande senza tool: nessun tool); *tempo di decisione* (`decision_ms_mean`) è il tempo medio per scegliere il tool e i suoi argomenti, in millisecondi, senza l'esecuzione del tool, senza le richieste fallite e senza quelle subito dopo una fallita (Ollama vi ricarica il modello e il tempo di caricamento non è registrato); *token di input* (`input_tokens_mean`) è la lunghezza media del testo dato al modello: cresce con il numero di tool; *n* sono le richieste a cui il modello ha risposto, *failed* quelle fallite (escluse da tutte le altre colonne).

## Tabella finale: tipo di query e tool set, per modello

### d1-omni:600m-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 160 | 229 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 187 | 308 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 217 | 502 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 290 | 677 | 10 | 0 |
| simple | all (36 tool) | 100,0 | 319 | 920 | 10 | 0 |
| medium | L1 (5 tool) | 30,0 | 161 | 225 | 10 | 0 |
| medium | L2 (10 tool) | 0,0 | 166 | 307 | 10 | 0 |
| medium | L3 (18 tool) | 0,0 | 216 | 501 | 10 | 0 |
| medium | L4 (25 tool) | 0,0 | 298 | 676 | 10 | 0 |
| medium | all (36 tool) | 0,0 | 328 | 919 | 10 | 0 |
| hard | L1 (5 tool) | 0,0 | 185 | 247 | 10 | 0 |
| hard | L2 (10 tool) | 0,0 | 206 | 348 | 10 | 0 |
| hard | L3 (18 tool) | 0,0 | 257 | 537 | 10 | 0 |
| hard | L4 (25 tool) | 0,0 | 340 | 712 | 10 | 0 |
| hard | all (36 tool) | 0,0 | 350 | 960 | 10 | 0 |
| ext | L1 (10 tool) | 80,6 | 193 | 318 | 180 | 0 |
| ext | L3 (18 tool) | 78,9 | 228 | 511 | 180 | 0 |
| ext | L4 (25 tool) | 76,1 | 300 | 686 | 180 | 0 |
| ext | all (36 tool) | 76,1 | 321 | 928 | 180 | 0 |

### d1-omni:latest

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 137 | 229 | 20 | 0 |
| simple | L2 (10 tool) | 100,0 | 163 | 308 | 20 | 0 |
| simple | L3 (18 tool) | 100,0 | 233 | 502 | 20 | 0 |
| simple | L4 (25 tool) | 100,0 | 290 | 677 | 20 | 0 |
| simple | all (36 tool) | 100,0 | 378 | 920 | 20 | 0 |
| medium | L1 (5 tool) | 30,0 | 146 | 225 | 10 | 0 |
| medium | L2 (10 tool) | 0,0 | 176 | 314 | 10 | 0 |
| medium | L3 (18 tool) | 0,0 | 216 | 501 | 10 | 0 |
| medium | L4 (25 tool) | 0,0 | 285 | 676 | 10 | 0 |
| medium | all (36 tool) | 0,0 | 376 | 919 | 10 | 0 |
| hard | L1 (5 tool) | 0,0 | 164 | 247 | 10 | 0 |
| hard | L2 (10 tool) | 0,0 | 207 | 348 | 10 | 0 |
| hard | L3 (18 tool) | 0,0 | 262 | 537 | 10 | 0 |
| hard | L4 (25 tool) | 0,0 | 334 | 712 | 10 | 0 |
| hard | all (36 tool) | 0,0 | 402 | 960 | 10 | 0 |
| ext | L1 (10 tool) | 80,6 | 171 | 318 | 180 | 0 |
| ext | L3 (18 tool) | 78,3 | 226 | 511 | 180 | 0 |
| ext | L4 (25 tool) | 76,1 | 287 | 686 | 180 | 0 |
| ext | all (36 tool) | 76,7 | 373 | 928 | 180 | 0 |

### d1:3b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 960 | 295 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 1060 | 359 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 1862 | 572 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 3706 | 1306 | 10 | 0 |
| simple | all (36 tool) | 100,0 | 5216 | 1777 | 10 | 0 |
| medium | L1 (5 tool) | 40,0 | 897 | 279 | 10 | 0 |
| medium | L2 (10 tool) | 20,0 | 1011 | 358 | 10 | 0 |
| medium | L3 (18 tool) | 0,0 | 1808 | 571 | 10 | 0 |
| medium | L4 (25 tool) | 0,0 | 3747 | 1305 | 10 | 0 |
| medium | all (36 tool) | 0,0 | 5036 | 1776 | 10 | 0 |
| hard | L1 (5 tool) | 100,0 | 550 | 365 | 10 | 0 |
| hard | L2 (10 tool) | 100,0 | 628 | 444 | 10 | 0 |
| hard | L3 (18 tool) | 100,0 | 842 | 657 | 10 | 0 |
| hard | L4 (25 tool) | 100,0 | 1536 | 1391 | 10 | 0 |
| hard | all (36 tool) | 100,0 | 1952 | 1862 | 10 | 0 |
| ext | L1 (10 tool) | 94,4 | 1092 | 370 | 180 | 0 |
| ext | L3 (18 tool) | 95,6 | 1885 | 583 | 180 | 0 |
| ext | L4 (25 tool) | 94,4 | 3007 | 1316 | 180 | 0 |
| ext | all (36 tool) | 92,8 | 4163 | 1786 | 180 | 0 |

### tev1:0.8b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 383 | 458 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 487 | 594 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 715 | 954 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 1216 | 1733 | 10 | 0 |
| simple | all (36 tool) | 80,0 | 1653 | 2409 | 10 | 0 |
| medium | L1 (5 tool) | 40,0 | 359 | 424 | 10 | 0 |
| medium | L2 (10 tool) | 90,0 | 470 | 593 | 10 | 0 |
| medium | L3 (18 tool) | 100,0 | 690 | 953 | 10 | 0 |
| medium | L4 (25 tool) | 50,0 | 1179 | 1732 | 10 | 0 |
| medium | all (36 tool) | 20,0 | 2344 | 3567 | 10 | 0 |
| hard | L1 (5 tool) | 40,0 | 462 | 557 | 10 | 0 |
| hard | L2 (10 tool) | 60,0 | 632 | 807 | 10 | 0 |
| hard | L3 (18 tool) | 90,0 | 920 | 1252 | 10 | 0 |
| hard | L4 (25 tool) | 100,0 | 1472 | 2064 | 10 | 0 |
| hard | all (36 tool) | 70,0 | 1760 | 2640 | 10 | 0 |

### tev1:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 369 | 458 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 477 | 594 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 665 | 954 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 1068 | 1733 | 10 | 0 |
| simple | all (36 tool) | 80,0 | 1392 | 2409 | 10 | 0 |
| medium | L1 (5 tool) | 40,0 | 353 | 424 | 10 | 0 |
| medium | L2 (10 tool) | 90,0 | 479 | 593 | 10 | 0 |
| medium | L3 (18 tool) | 100,0 | 650 | 953 | 10 | 0 |
| medium | L4 (25 tool) | 50,0 | 1058 | 1732 | 10 | 0 |
| medium | all (36 tool) | 30,0 | 1889 | 3405 | 10 | 0 |
| hard | L1 (5 tool) | 30,0 | 418 | 524 | 10 | 0 |
| hard | L2 (10 tool) | 60,0 | 636 | 807 | 10 | 0 |
| hard | L3 (18 tool) | 90,0 | 878 | 1252 | 10 | 0 |
| hard | L4 (25 tool) | 100,0 | 1271 | 2064 | 10 | 0 |
| hard | all (36 tool) | 70,0 | 1529 | 2640 | 10 | 0 |
| ext | L1 (10 tool) | 95,6 | 493 | 646 | 180 | 0 |
| ext | L3 (18 tool) | 95,0 | 667 | 1007 | 180 | 0 |
| ext | L4 (25 tool) | 96,7 | 1065 | 1783 | 180 | 0 |
| ext | all (36 tool) | 65,0 | 1540 | 2802 | 180 | 0 |

### tev1:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 1500 | 458 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 1917 | 594 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 2839 | 954 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 4936 | 1733 | 10 | 0 |
| simple | all (36 tool) | 100,0 | 6669 | 2409 | 10 | 0 |
| medium | L1 (5 tool) | 100,0 | 1374 | 424 | 10 | 0 |
| medium | L2 (10 tool) | 100,0 | 1938 | 593 | 10 | 0 |
| medium | L3 (18 tool) | 60,0 | 2790 | 953 | 10 | 0 |
| medium | L4 (25 tool) | 30,0 | 4911 | 1732 | 10 | 0 |
| medium | all (36 tool) | 20,0 | 6595 | 2408 | 10 | 0 |
| hard | L1 (5 tool) | 100,0 | 2363 | 756 | 10 | 0 |
| hard | L2 (10 tool) | 100,0 | 2906 | 925 | 10 | 0 |
| hard | L3 (18 tool) | 100,0 | 3791 | 1285 | 10 | 0 |
| hard | L4 (25 tool) | 100,0 | 5944 | 2064 | 10 | 0 |
| hard | all (36 tool) | 90,0 | 7528 | 2722 | 10 | 0 |
| ext | L1 (10 tool) | 96,7 | 2015 | 647 | 180 | 0 |
| ext | L3 (18 tool) | 99,4 | 2843 | 1007 | 180 | 0 |
| ext | L4 (25 tool) | 96,7 | 4864 | 1786 | 180 | 0 |
| ext | all (36 tool) | 97,8 | 6440 | 2462 | 180 | 0 |

### granite4:350m

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 787 | 829 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 821 | 996 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 959 | 1617 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 1363 | 3258 | 10 | 0 |
| simple | all (36 tool) | 80,0 | 1693 | 4423 | 10 | 0 |
| medium | L1 (5 tool) | 80,0 | 899 | 787 | 10 | 0 |
| medium | L2 (10 tool) | 20,0 | 983 | 995 | 10 | 0 |
| medium | L3 (18 tool) | 20,0 | 1124 | 1625 | 10 | 0 |
| medium | L4 (25 tool) | 10,0 | 1469 | 3283 | 10 | 0 |
| medium | all (36 tool) | 0,0 | 1722 | 4465 | 10 | 0 |
| hard | L1 (5 tool) | 100,0 | 1101 | 787 | 10 | 0 |
| hard | L2 (10 tool) | 80,0 | 1389 | 995 | 10 | 0 |
| hard | L3 (18 tool) | 88,9 | 1130 | 1616 | 9 | 1 |
| hard | L4 (25 tool) | 90,0 | 1782 | 3257 | 10 | 0 |
| hard | all (36 tool) | 100,0 | 2050 | 4422 | 10 | 0 |
| ext | L1 (10 tool) | 80,7 | 883 | 995 | 176 | 4 |
| ext | L3 (18 tool) | 82,1 | 1095 | 1619 | 179 | 1 |
| ext | L4 (25 tool) | 83,3 | 1414 | 3259 | 174 | 6 |
| ext | all (36 tool) | 82,2 | 1703 | 4424 | 174 | 6 |

### granite4:3b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 2405 | 829 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 2798 | 996 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 3606 | 1617 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 6120 | 3258 | 9 | 1 |
| simple | all (36 tool) | 100,0 | 8537 | 4423 | 9 | 1 |
| medium | L1 (5 tool) | 100,0 | 3754 | 787 | 8 | 2 |
| medium | L2 (10 tool) | 100,0 | 4221 | 995 | 10 | 0 |
| medium | L3 (18 tool) | 87,5 | 5469 | 1616 | 8 | 2 |
| medium | L4 (25 tool) | 77,8 | 11218 | 3257 | 9 | 1 |
| medium | all (36 tool) | 33,3 | 14565 | 4422 | 9 | 1 |
| hard | L1 (5 tool) | 0,0 | 2680 | 787 | 7 | 3 |
| hard | L2 (10 tool) | 0,0 | 3329 | 995 | 10 | 0 |
| hard | L3 (18 tool) | 22,2 | 4108 | 1616 | 9 | 1 |
| hard | L4 (25 tool) | 33,3 | 7103 | 3257 | 9 | 1 |
| hard | all (36 tool) | 33,3 | 8881 | 4422 | 9 | 1 |
| ext | L1 (10 tool) | 100,0 | 2955 | 995 | 155 | 25 |
| ext | L3 (18 tool) | 99,3 | 3826 | 1616 | 153 | 27 |
| ext | L4 (25 tool) | 98,1 | 6371 | 3257 | 158 | 22 |
| ext | all (36 tool) | 97,5 | 8407 | 4422 | 158 | 22 |

### lfm2.5-thinking:1.2b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 28,6 | 48111 | 849 | 7 | 3 |
| simple | L2 (10 tool) | 50,0 | 27840 | 1029 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 10182 | 1761 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 9349 | 3862 | 10 | 0 |
| simple | all (36 tool) | 100,0 | 8277 | 5220 | 9 | 1 |
| medium | L1 (5 tool) | 0,0 | 28679 | 804 | 9 | 1 |
| medium | L2 (10 tool) | 0,0 | 20416 | 1027 | 9 | 1 |
| medium | L3 (18 tool) | 10,0 | 16999 | 1759 | 10 | 0 |
| medium | L4 (25 tool) | 40,0 | 14103 | 3861 | 10 | 0 |
| medium | all (36 tool) | 10,0 | 19175 | 5219 | 10 | 0 |
| hard | L1 (5 tool) | 10,0 | 32496 | 804 | 10 | 0 |
| hard | L2 (10 tool) | 90,0 | 23024 | 1027 | 10 | 0 |
| hard | L3 (18 tool) | 100,0 | 15848 | 1760 | 10 | 0 |
| hard | L4 (25 tool) | 88,9 | 21859 | 3861 | 9 | 1 |
| hard | all (36 tool) | 100,0 | 18759 | 5219 | 9 | 1 |
| ext | L1 (10 tool) | 77,1 | 13083 | 1028 | 35 | 1 |
| ext | L3 (18 tool) | 88,9 | 13133 | 1760 | 36 | 0 |
| ext | L4 (25 tool) | 94,3 | 11181 | 3861 | 35 | 1 |
| ext | all (36 tool) | 91,4 | 13526 | 5219 | 35 | 1 |

### nemotron-3-nano:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 5210 | 1291 | 8 | 2 |
| simple | L2 (10 tool) | 100,0 | 5814 | 1492 | 4 | 6 |
| simple | L3 (18 tool) | 88,9 | 7055 | 2474 | 9 | 1 |
| simple | L4 (25 tool) | 80,0 | 11405 | 5158 | 10 | 0 |
| simple | all (36 tool) | 100,0 | 15387 | 6947 | 7 | 3 |
| medium | L1 (5 tool) | 100,0 | 8184 | 1239 | 7 | 3 |
| medium | L2 (10 tool) | 100,0 | 9625 | 1491 | 6 | 4 |
| medium | L3 (18 tool) | 100,0 | 13414 | 2473 | 8 | 2 |
| medium | L4 (25 tool) | 85,7 | 19469 | 5157 | 7 | 3 |
| medium | all (36 tool) | 100,0 | 23923 | 6946 | 7 | 3 |
| hard | L1 (5 tool) | 0,0 | 24218 | 1239 | 6 | 4 |
| hard | L2 (10 tool) | 0,0 | – | 1491 | 4 | 6 |
| hard | L3 (18 tool) | 28,6 | 20529 | 2473 | 7 | 3 |
| hard | L4 (25 tool) | 28,6 | 27614 | 5157 | 7 | 3 |
| hard | all (36 tool) | 16,7 | 48040 | 6946 | 6 | 4 |
| ext | L1 (10 tool) | 87,1 | 6387 | 1491 | 31 | 5 |
| ext | L3 (18 tool) | 88,9 | 8777 | 2473 | 27 | 9 |
| ext | L4 (25 tool) | 95,8 | 13766 | 5158 | 24 | 12 |
| ext | all (36 tool) | 89,3 | 16524 | 6947 | 28 | 8 |

### qwen3.5:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 4130 | 1034 | 9 | 1 |
| simple | L2 (10 tool) | 100,0 | 4296 | 1242 | 10 | 0 |
| simple | L3 (18 tool) | 100,0 | 4800 | 1999 | 9 | 1 |
| simple | L4 (25 tool) | 100,0 | 5734 | 3897 | 9 | 1 |
| simple | all (36 tool) | 100,0 | 6047 | 5297 | 10 | 0 |
| medium | L1 (5 tool) | 55,6 | 14911 | 982 | 9 | 1 |
| medium | L2 (10 tool) | 70,0 | 16969 | 1241 | 10 | 0 |
| medium | L3 (18 tool) | 33,3 | 18842 | 1998 | 9 | 1 |
| medium | L4 (25 tool) | 40,0 | 16547 | 3896 | 10 | 0 |
| medium | all (36 tool) | 30,0 | 21213 | 5296 | 10 | 0 |
| hard | L1 (5 tool) | 80,0 | 12881 | 982 | 10 | 0 |
| hard | L2 (10 tool) | 33,3 | 11016 | 1241 | 9 | 1 |
| hard | L3 (18 tool) | 30,0 | 8166 | 1998 | 10 | 0 |
| hard | L4 (25 tool) | 40,0 | 10516 | 3896 | 10 | 0 |
| hard | all (36 tool) | 25,0 | 12532 | 5296 | 8 | 2 |
| ext | L1 (10 tool) | 91,2 | 8178 | 1241 | 34 | 2 |
| ext | L3 (18 tool) | 91,2 | 9064 | 1999 | 34 | 2 |
| ext | L4 (25 tool) | 94,1 | 9388 | 3897 | 34 | 2 |
| ext | all (36 tool) | 91,4 | 8308 | 5297 | 35 | 1 |

### qwen3.5:2b-q8_0

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| simple | L1 (6 tool) | 100,0 | 4594 | 1034 | 10 | 0 |
| simple | L2 (10 tool) | 100,0 | 5037 | 1242 | 8 | 2 |
| simple | L3 (18 tool) | 100,0 | 5224 | 1999 | 10 | 0 |
| simple | L4 (25 tool) | 100,0 | 6834 | 3897 | 10 | 0 |
| simple | all (36 tool) | 100,0 | 7353 | 5297 | 9 | 1 |
| medium | L1 (5 tool) | 77,8 | 9610 | 982 | 9 | 1 |
| medium | L2 (10 tool) | 75,0 | 12631 | 1241 | 8 | 2 |
| medium | L3 (18 tool) | 66,7 | 12579 | 1998 | 9 | 1 |
| medium | L4 (25 tool) | 90,0 | 14839 | 3896 | 10 | 0 |
| medium | all (36 tool) | 62,5 | 27745 | 5296 | 8 | 2 |
| hard | L1 (5 tool) | 11,1 | 11331 | 982 | 9 | 1 |
| hard | L2 (10 tool) | 50,0 | 11818 | 1241 | 10 | 0 |
| hard | L3 (18 tool) | 14,3 | 12737 | 1998 | 7 | 3 |
| hard | L4 (25 tool) | 25,0 | 14099 | 3896 | 8 | 2 |
| hard | all (36 tool) | 75,0 | 13970 | 5296 | 8 | 2 |
| ext | L1 (10 tool) | 96,7 | 6189 | 1242 | 30 | 6 |
| ext | L3 (18 tool) | 93,8 | 8278 | 1998 | 32 | 4 |
| ext | L4 (25 tool) | 93,3 | 11588 | 3896 | 30 | 6 |
| ext | all (36 tool) | 96,6 | 10830 | 5296 | 29 | 7 |
