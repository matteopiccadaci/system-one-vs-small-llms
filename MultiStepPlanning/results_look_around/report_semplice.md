# Report semplificato dei test di pianificazione

675 richieste, 9 modelli: tev1:0.8b-bf16, tev1:4b-q4_K_M, granite4:350m, granite4:3b, lfm2.5-thinking:1.2b, nemotron-3-nano:4b, qwen3.5:0.8b-bf16, qwen3.5:2b-q8_0, qwen3.5:4b-q4_K_M. Le definizioni di tool set e delle frasi sono prima della tabella finale.

## Tool choice and decision time (piano giusto e tempo di decisione)

Ogni *richiesta* è una frase data al modello, che deve scegliere **la sequenza** di tool giusta (2 o 3, uno dopo l'altro) tra un elenco. Nulla viene eseguito sul robot. La tabella riunisce tutte le richieste di una frase, qualunque fosse la lunghezza dell'elenco (il dettaglio per elenco è nella tabella finale). *Primo passo giusto* separa chi sbaglia già la prima azione da chi la indovina ma poi non completa il piano. Il *tempo di decisione* è il tempo per fare il piano intero, senza il caricamento del modello in memoria (che Ollama rifà dopo un crash). Percentuali e tempo sono calcolati sulle richieste a cui il modello ha risposto: una richiesta *fallita* (Ollama si è bloccato o non ha risposto in tempo) non è un piano sbagliato ed è contata a parte.

| Modello | Query | Tipo di query | Richieste | Piano giusto | Primo passo giusto | Tempo di decisione medio (s) | Richieste fallite |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | go_then_right | 2 tool | 15 | 0,0 % | 6,7 % | 3,72 | 0 |
| tev1:0.8b-bf16 | look_then_person | 2 tool | 15 | 0,0 % | 26,7 % | 2,66 | 0 |
| tev1:0.8b-bf16 | person_then_stop | 2 tool | 15 | 26,7 % | 53,3 % | 3,10 | 0 |
| tev1:0.8b-bf16 | battery_and_look | 2 tool | 15 | 0,0 % | 93,3 % | 4,07 | 0 |
| tev1:0.8b-bf16 | look_backpack_left | 3 tool | 15 | 0,0 % | 0,0 % | 3,23 | 0 |
| tev1:4b-q4_K_M | go_then_right | 2 tool | 15 | 80,0 % | 80,0 % | 14,71 | 0 |
| tev1:4b-q4_K_M | look_then_person | 2 tool | 15 | 46,7 % | 46,7 % | 11,55 | 0 |
| tev1:4b-q4_K_M | person_then_stop | 2 tool | 15 | 93,3 % | 93,3 % | 11,95 | 0 |
| tev1:4b-q4_K_M | battery_and_look | 2 tool | 15 | 0,0 % | 100,0 % | 10,61 | 0 |
| tev1:4b-q4_K_M | look_backpack_left | 3 tool | 15 | 0,0 % | 0,0 % | 13,45 | 0 |
| granite4:350m | go_then_right | 2 tool | 15 | 35,7 % | 71,4 % | 2,87 | 1 |
| granite4:350m | look_then_person | 2 tool | 15 | 26,7 % | 33,3 % | 2,66 | 0 |
| granite4:350m | person_then_stop | 2 tool | 15 | 40,0 % | 46,7 % | 2,56 | 0 |
| granite4:350m | battery_and_look | 2 tool | 15 | 6,7 % | 100,0 % | 1,68 | 0 |
| granite4:350m | look_backpack_left | 3 tool | 15 | 13,3 % | 33,3 % | 3,31 | 0 |
| granite4:3b | go_then_right | 2 tool | 15 | 92,9 % | 100,0 % | 7,85 | 1 |
| granite4:3b | look_then_person | 2 tool | 15 | 93,3 % | 100,0 % | 9,74 | 0 |
| granite4:3b | person_then_stop | 2 tool | 15 | 69,2 % | 92,3 % | 7,34 | 2 |
| granite4:3b | battery_and_look | 2 tool | 15 | 57,1 % | 100,0 % | 9,06 | 1 |
| granite4:3b | look_backpack_left | 3 tool | 15 | 100,0 % | 100,0 % | 11,03 | 0 |
| lfm2.5-thinking:1.2b | go_then_right | 2 tool | 15 | 73,3 % | 73,3 % | 32,56 | 0 |
| lfm2.5-thinking:1.2b | look_then_person | 2 tool | 15 | 13,3 % | 20,0 % | 28,98 | 0 |
| lfm2.5-thinking:1.2b | person_then_stop | 2 tool | 15 | 73,3 % | 93,3 % | 23,59 | 0 |
| lfm2.5-thinking:1.2b | battery_and_look | 2 tool | 15 | 20,0 % | 100,0 % | 8,98 | 0 |
| lfm2.5-thinking:1.2b | look_backpack_left | 3 tool | 15 | 6,7 % | 13,3 % | 30,72 | 0 |
| nemotron-3-nano:4b | go_then_right | 2 tool | 15 | 55,6 % | 66,7 % | 52,37 | 6 |
| nemotron-3-nano:4b | look_then_person | 2 tool | 15 | 66,7 % | 100,0 % | 47,21 | 0 |
| nemotron-3-nano:4b | person_then_stop | 2 tool | 15 | 30,8 % | 46,2 % | 40,14 | 2 |
| nemotron-3-nano:4b | battery_and_look | 2 tool | 15 | 9,1 % | 81,8 % | 23,90 | 4 |
| nemotron-3-nano:4b | look_backpack_left | 3 tool | 15 | 27,3 % | 100,0 % | 77,79 | 4 |
| qwen3.5:0.8b-bf16 | go_then_right | 2 tool | 15 | 15,4 % | 38,5 % | 47,98 | 2 |
| qwen3.5:0.8b-bf16 | look_then_person | 2 tool | 15 | 78,6 % | 100,0 % | 32,92 | 1 |
| qwen3.5:0.8b-bf16 | person_then_stop | 2 tool | 15 | 42,9 % | 50,0 % | 32,12 | 1 |
| qwen3.5:0.8b-bf16 | battery_and_look | 2 tool | 15 | 100,0 % | 100,0 % | 22,98 | 0 |
| qwen3.5:0.8b-bf16 | look_backpack_left | 3 tool | 15 | 53,3 % | 100,0 % | 41,56 | 0 |
| qwen3.5:2b-q8_0 | go_then_right | 2 tool | 15 | 85,7 % | 92,9 % | 27,17 | 1 |
| qwen3.5:2b-q8_0 | look_then_person | 2 tool | 15 | 92,3 % | 100,0 % | 24,59 | 2 |
| qwen3.5:2b-q8_0 | person_then_stop | 2 tool | 15 | 100,0 % | 100,0 % | 25,61 | 1 |
| qwen3.5:2b-q8_0 | battery_and_look | 2 tool | 15 | 35,7 % | 100,0 % | 14,44 | 1 |
| qwen3.5:2b-q8_0 | look_backpack_left | 3 tool | 15 | 100,0 % | 100,0 % | 30,28 | 0 |
| qwen3.5:4b-q4_K_M | go_then_right | 2 tool | 15 | 100,0 % | 100,0 % | 41,78 | 2 |
| qwen3.5:4b-q4_K_M | look_then_person | 2 tool | 15 | 92,3 % | 100,0 % | 34,98 | 2 |
| qwen3.5:4b-q4_K_M | person_then_stop | 2 tool | 15 | 66,7 % | 88,9 % | 39,15 | 6 |
| qwen3.5:4b-q4_K_M | battery_and_look | 2 tool | 15 | 0,0 % | 100,0 % | 18,78 | 6 |
| qwen3.5:4b-q4_K_M | look_backpack_left | 3 tool | 15 | 100,0 % | 100,0 % | 39,29 | 5 |

## Tools chosen (errori più frequenti)

Per ogni modello, gli errori che si ripetono (al massimo 5, almeno 2 volte): il piano che *doveva* fare, quello che ha fatto, quante volte, la quota sulle richieste del modello e le frasi in cui capita più spesso. Gli errori isolati sono sommati in «altri errori». Tra parentesi il tipo di errore quando non si vede dal piano (si ferma prima, passi in più, ordine sbagliato, argomenti sbagliati); «(nessun tool)» vuol dire che il modello ha deciso che nessun tool serve.

| Modello | Doveva fare | Ha fatto | Volte | Quota | Query più colpite |
| --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | get_battery_state → look_around | get_battery_state → get_battery_state → get_battery_state → get_battery_state → get_battery_state | 12 | 16,0 % | battery_and_look |
| tev1:0.8b-bf16 | look_around → go_to_detected_object | (nessun tool) | 8 | 10,7 % | look_then_person |
| tev1:0.8b-bf16 | go_to_detected_object → stop_robot | (nessun tool) | 5 | 6,7 % | person_then_stop |
| tev1:0.8b-bf16 | look_around → go_to_detected_object → move_robot | (nessun tool) | 4 | 5,3 % | look_backpack_left |
| tev1:0.8b-bf16 | look_around → go_to_detected_object → move_robot | go_to_detected_object → move_robot | 3 | 4,0 % | look_backpack_left |
| tev1:0.8b-bf16 | altri errori | (sparsi) | 39 | 52,0 % | – |
| tev1:4b-q4_K_M | look_around → go_to_detected_object → move_robot | go_to_detected_object → move_robot | 15 | 20,0 % | look_backpack_left |
| tev1:4b-q4_K_M | get_battery_state → look_around | get_battery_state → get_battery_state | 9 | 12,0 % | battery_and_look |
| tev1:4b-q4_K_M | look_around → go_to_detected_object | go_to_detected_object | 6 | 8,0 % | look_then_person |
| tev1:4b-q4_K_M | get_battery_state → look_around | get_battery_state (si ferma prima) | 6 | 8,0 % | battery_and_look |
| tev1:4b-q4_K_M | go_to_detected_object → move_robot | move_robot → go_to_detected_object → move_robot (ordine sbagliato) | 3 | 4,0 % | go_then_right |
| tev1:4b-q4_K_M | altri errori | (sparsi) | 3 | 4,0 % | – |
| granite4:350m | get_battery_state → look_around | get_battery_state (si ferma prima) | 14 | 18,9 % | battery_and_look |
| granite4:350m | look_around → go_to_detected_object | get_message_details → go_to_detected_object | 4 | 5,4 % | look_then_person |
| granite4:350m | look_around → go_to_detected_object → move_robot | get_message_details → go_to_detected_object → move_robot | 2 | 2,7 % | look_backpack_left |
| granite4:350m | go_to_detected_object → stop_robot | move_robot → go_to_detected_object | 2 | 2,7 % | person_then_stop |
| granite4:350m | look_around → go_to_detected_object → move_robot | look_around → move_robot | 2 | 2,7 % | look_backpack_left |
| granite4:350m | altri errori | (sparsi) | 32 | 43,2 % | – |
| granite4:3b | get_battery_state → look_around | get_battery_state (si ferma prima) | 6 | 8,5 % | battery_and_look |
| granite4:3b | go_to_detected_object → stop_robot | go_to_detected_object → stop_robot → stop_robot (passi in più) | 3 | 4,2 % | person_then_stop |
| granite4:3b | altri errori | (sparsi) | 3 | 4,2 % | – |
| lfm2.5-thinking:1.2b | get_battery_state → look_around | get_battery_state (si ferma prima) | 12 | 16,0 % | battery_and_look |
| lfm2.5-thinking:1.2b | look_around → go_to_detected_object | (nessun tool) | 9 | 12,0 % | look_then_person |
| lfm2.5-thinking:1.2b | look_around → go_to_detected_object → move_robot | (nessun tool) | 7 | 9,3 % | look_backpack_left |
| lfm2.5-thinking:1.2b | go_to_detected_object → move_robot | (nessun tool) | 4 | 5,3 % | go_then_right |
| lfm2.5-thinking:1.2b | go_to_detected_object → stop_robot | go_to_detected_object (si ferma prima) | 3 | 4,0 % | person_then_stop |
| lfm2.5-thinking:1.2b | altri errori | (sparsi) | 12 | 16,0 % | – |
| nemotron-3-nano:4b | get_battery_state → look_around | get_battery_state (si ferma prima) | 8 | 13,6 % | battery_and_look |
| nemotron-3-nano:4b | look_around → go_to_detected_object → move_robot | look_around → go_to_detected_object (si ferma prima) | 4 | 6,8 % | look_backpack_left |
| nemotron-3-nano:4b | go_to_detected_object → stop_robot | look_around → go_to_detected_object → stop_robot (ordine sbagliato) | 4 | 6,8 % | person_then_stop |
| nemotron-3-nano:4b | look_around → go_to_detected_object | look_around (si ferma prima) | 2 | 3,4 % | look_then_person |
| nemotron-3-nano:4b | altri errori | (sparsi) | 18 | 30,5 % | – |
| qwen3.5:0.8b-bf16 | go_to_detected_object → move_robot | look_around → go_to_detected_object → move_robot (ordine sbagliato) | 6 | 8,5 % | go_then_right |
| qwen3.5:0.8b-bf16 | go_to_detected_object → stop_robot | look_around → go_to_detected_object → stop_robot (ordine sbagliato) | 5 | 7,0 % | person_then_stop |
| qwen3.5:0.8b-bf16 | look_around → go_to_detected_object → move_robot | look_around → go_to_detected_object → stop_robot | 2 | 2,8 % | look_backpack_left |
| qwen3.5:0.8b-bf16 | look_around → go_to_detected_object | look_around → go_to_detected_object → stop_robot (passi in più) | 2 | 2,8 % | look_then_person |
| qwen3.5:0.8b-bf16 | altri errori | (sparsi) | 14 | 19,7 % | – |
| qwen3.5:2b-q8_0 | get_battery_state → look_around | get_battery_state (si ferma prima) | 9 | 12,9 % | battery_and_look |
| qwen3.5:2b-q8_0 | altri errori | (sparsi) | 3 | 4,3 % | – |
| qwen3.5:4b-q4_K_M | get_battery_state → look_around | get_battery_state (si ferma prima) | 9 | 16,7 % | battery_and_look |
| qwen3.5:4b-q4_K_M | go_to_detected_object → stop_robot | go_to_detected_object (si ferma prima) | 2 | 3,7 % | person_then_stop |
| qwen3.5:4b-q4_K_M | altri errori | (sparsi) | 2 | 3,7 % | – |

## Board load (carico della scheda, rispetto al riposo)

| Modello | Richieste | RAM (MB): riposo → carico | CPU (%): riposo → carico | Potenza (W): riposo → carico | Energia per richiesta (J) | …di cui oltre il riposo (J) | Temp. max (°C) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | 75 | 5296 → 5350 (max 5388) | 37,1 → 37,6 | 6,45 → 12,58 | 51,6 | 30,0 | 74,8 |
| tev1:4b-q4_K_M | 75 | 3271 → 7058 (max 7140) | 38,9 → 51,1 | 6,37 → 13,15 | 167,3 | 87,9 | 74,7 |
| granite4:350m | 75 | 4286 → 5615 (max 7365) | 44,4 → 57,8 | 6,86 → 11,93 | 32,3 | 14,2 | 68,2 |
| granite4:3b | 75 | 5892 → 5574 (max 7300) | 43,2 → 26,7 | 6,72 → 13,80 | 131,9 | 70,9 | 74,7 |
| lfm2.5-thinking:1.2b | 75 | 3405 → 4373 (max 6076) | 13,3 → 56,0 | 3,85 → 18,44 | 473,7 | 377,6 | 74,5 |
| nemotron-3-nano:4b | 75 | 6163 → 5728 (max 7171) | 13,1 → 27,0 | 3,93 → 14,76 | 881,1 | 689,8 | 79,3 |
| qwen3.5:0.8b-bf16 | 75 | 4689 → 5402 (max 6946) | 13,8 → 32,4 | 3,88 → 12,96 | 477,4 | 339,5 | 74,5 |
| qwen3.5:2b-q8_0 | 75 | 5938 → 5912 (max 7058) | 13,5 → 31,9 | 3,92 → 13,95 | 368,2 | 271,2 | 74,8 |
| qwen3.5:4b-q4_K_M | 75 | 1749 → 5943 (max 7213) | 13,4 → 22,0 | 3,99 → 11,29 | 472,6 | 333,1 | 74,8 |

*Riposo* = la scheda ferma, misurata per 30 secondi all'inizio di ogni run: cambia da un run all'altro, quindi i confronti tra modelli sono indicativi. Una *richiesta* è un piano intero (tutte le chiamate al modello). L'energia è la potenza media dell'intera scheda × il tempo di decisione (il piano senza il caricamento del modello), non solo quella del modello; le richieste fallite non hanno energia. Sulle richieste più brevi di ~2 s si hanno 1-2 campioni e il valore è poco affidabile.

## Come leggere le tabelle

Il robot offre al modello un elenco di *tool* (strumenti), fino a 36. Per vedere se un elenco lungo confonde il modello, ogni frase viene provata con elenchi via via più lunghi, ciascuno contenuto nel successivo. Il **tool set** dice quale:

- **L1** (5 tool): i tool del robot (vedere con la ZED, andare verso un oggetto, fermarsi, muoversi, leggere la batteria) e quelli che le frasi richiedono.
- **L2** (10 tool): in più la lettura di topic, nodi, servizi, azioni e della versione di ROS.
- **L3** (18 tool): in più i tool di dettaglio su topic, nodi, servizi e azioni.
- **L4** (25 tool): in più la sottoscrizione ai messaggi e i tool che comandano il robot o ne cambiano lo stato (pubblicare messaggi, chiamare servizi, mandare o annullare azioni).
- **all** (L5): tutti i tool del server, 36 in tutto.

**Frasi provate** (il *tipo di query* è il numero di tool che la frase richiede)

- **go_then_right** (2 tool): «Go towards the backpack, then go right.» → giusto: `go_to_detected_object(backpack) → move_robot(right)`.
- **look_then_person** (2 tool): «Tell me what you see, then go to the person.» → giusto: `look_around → go_to_detected_object(person)`.
- **person_then_stop** (2 tool): «Go towards the person, then stop.» → giusto: `go_to_detected_object(person) → stop_robot`.
- **battery_and_look** (2 tool): «Check the battery and tell me what you see.» → giusto: `get_battery_state → look_around` (in qualsiasi ordine).
- **look_backpack_left** (3 tool): «Tell me what you see, go towards the backpack, then go left.» → giusto: `look_around → go_to_detected_object(backpack) → move_robot(left)`.

**Colonne**: *piano giusto* (`pass_percentage`) è la quota di richieste in cui il modello ha fatto esattamente la sequenza attesa: i tool giusti, nell'ordine giusto (salvo le frasi senza ordine), con gli argomenti attesi tra parentesi, senza passi in più o in meno; *tempo di decisione* (`decision_ms_mean`) è il tempo medio di un piano intero in millisecondi, senza il caricamento del modello e senza le richieste fallite; *token di input* (`input_tokens_mean`) è la lunghezza del testo dato al modello, sommata su tutte le sue chiamate del piano: cresce con il numero di tool e con i passi; *n* sono le richieste a cui il modello ha risposto, *failed* quelle fallite (escluse da tutte le altre colonne).

## Tabella finale: tipo di query e tool set, per modello

### tev1:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 8,3 | 688 | 955 | 12 | 0 |
| 2 tool | L2 (10 tool) | 0,0 | 1575 | 2391 | 12 | 0 |
| 2 tool | L3 (18 tool) | 8,3 | 1992 | 3354 | 12 | 0 |
| 2 tool | L4 (25 tool) | 16,7 | 4684 | 8539 | 12 | 0 |
| 2 tool | all (36 tool) | 0,0 | 7990 | 15196 | 12 | 0 |
| 3 tool | L1 (5 tool) | 0,0 | 357 | 452 | 3 | 0 |
| 3 tool | L2 (10 tool) | 0,0 | 1859 | 2728 | 3 | 0 |
| 3 tool | L3 (18 tool) | 0,0 | 1633 | 2673 | 3 | 0 |
| 3 tool | L4 (25 tool) | 0,0 | 4149 | 7529 | 3 | 0 |
| 3 tool | all (36 tool) | 0,0 | 8150 | 15514 | 3 | 0 |

### tev1:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 50,0 | 4867 | 1443 | 12 | 0 |
| 2 tool | L2 (10 tool) | 58,3 | 6865 | 2026 | 12 | 0 |
| 2 tool | L3 (18 tool) | 75,0 | 10144 | 3267 | 12 | 0 |
| 2 tool | L4 (25 tool) | 41,7 | 16653 | 5491 | 12 | 0 |
| 2 tool | all (36 tool) | 50,0 | 22485 | 7621 | 12 | 0 |
| 3 tool | L1 (5 tool) | 0,0 | 6523 | 1930 | 3 | 0 |
| 3 tool | L2 (10 tool) | 0,0 | 8496 | 2437 | 3 | 0 |
| 3 tool | L3 (18 tool) | 0,0 | 10928 | 3517 | 3 | 0 |
| 3 tool | L4 (25 tool) | 0,0 | 17816 | 5854 | 3 | 0 |
| 3 tool | all (36 tool) | 0,0 | 23497 | 7882 | 3 | 0 |

### granite4:350m

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 33,3 | 2117 | 2153 | 12 | 0 |
| 2 tool | L2 (10 tool) | 16,7 | 2109 | 3238 | 12 | 0 |
| 2 tool | L3 (18 tool) | 41,7 | 2239 | 3978 | 12 | 0 |
| 2 tool | L4 (25 tool) | 33,3 | 2563 | 7807 | 12 | 0 |
| 2 tool | all (36 tool) | 9,1 | 3201 | 11905 | 11 | 1 |
| 3 tool | L1 (5 tool) | 0,0 | 3089 | 3712 | 3 | 0 |
| 3 tool | L2 (10 tool) | 33,3 | 3185 | 5846 | 3 | 0 |
| 3 tool | L3 (18 tool) | 33,3 | 3157 | 5204 | 3 | 0 |
| 3 tool | L4 (25 tool) | 0,0 | 3242 | 11245 | 3 | 0 |
| 3 tool | all (36 tool) | 0,0 | 3859 | 16651 | 3 | 0 |

### granite4:3b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 63,6 | 7011 | 2559 | 11 | 1 |
| 2 tool | L2 (10 tool) | 91,7 | 6776 | 3131 | 12 | 0 |
| 2 tool | L3 (18 tool) | 100,0 | 8389 | 5179 | 11 | 1 |
| 2 tool | L4 (25 tool) | 66,7 | 9628 | 9824 | 12 | 0 |
| 2 tool | all (36 tool) | 70,0 | 11205 | 11758 | 10 | 2 |
| 3 tool | L1 (5 tool) | 100,0 | 7537 | 3824 | 3 | 0 |
| 3 tool | L2 (10 tool) | 100,0 | 8120 | 4666 | 3 | 0 |
| 3 tool | L3 (18 tool) | 100,0 | 11879 | 7148 | 3 | 0 |
| 3 tool | L4 (25 tool) | 100,0 | 13714 | 13714 | 3 | 0 |
| 3 tool | all (36 tool) | 100,0 | 13924 | 18356 | 3 | 0 |

### lfm2.5-thinking:1.2b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 75,0 | 28338 | 2268 | 12 | 0 |
| 2 tool | L2 (10 tool) | 50,0 | 19029 | 2621 | 12 | 0 |
| 2 tool | L3 (18 tool) | 33,3 | 23693 | 3472 | 12 | 0 |
| 2 tool | L4 (25 tool) | 41,7 | 22261 | 8277 | 12 | 0 |
| 2 tool | all (36 tool) | 25,0 | 24308 | 9694 | 12 | 0 |
| 3 tool | L1 (5 tool) | 33,3 | 31805 | 1830 | 3 | 0 |
| 3 tool | L2 (10 tool) | 0,0 | 44061 | 2815 | 3 | 0 |
| 3 tool | L3 (18 tool) | 0,0 | 22378 | 2854 | 3 | 0 |
| 3 tool | L4 (25 tool) | 0,0 | 29876 | 7560 | 3 | 0 |
| 3 tool | all (36 tool) | 0,0 | 25490 | 9611 | 3 | 0 |

### nemotron-3-nano:4b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 60,0 | 25715 | 4959 | 10 | 2 |
| 2 tool | L2 (10 tool) | 44,4 | 29002 | 5833 | 9 | 3 |
| 2 tool | L3 (18 tool) | 36,4 | 42668 | 9477 | 11 | 1 |
| 2 tool | L4 (25 tool) | 45,5 | 34804 | 15514 | 11 | 1 |
| 2 tool | all (36 tool) | 14,3 | 84820 | 24413 | 7 | 5 |
| 3 tool | L1 (5 tool) | 50,0 | 133271 | 10937 | 2 | 1 |
| 3 tool | L2 (10 tool) | 0,0 | 32876 | 5669 | 1 | 2 |
| 3 tool | L3 (18 tool) | 0,0 | 52274 | 10330 | 2 | 1 |
| 3 tool | L4 (25 tool) | 33,3 | 110246 | 27638 | 3 | 0 |
| 3 tool | all (36 tool) | 33,3 | 40334 | 24356 | 3 | 0 |

### qwen3.5:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 75,0 | 27372 | 3566 | 12 | 0 |
| 2 tool | L2 (10 tool) | 72,7 | 29394 | 4655 | 11 | 1 |
| 2 tool | L3 (18 tool) | 60,0 | 31721 | 6990 | 10 | 2 |
| 2 tool | L4 (25 tool) | 50,0 | 39558 | 15165 | 12 | 0 |
| 2 tool | all (36 tool) | 45,5 | 39572 | 19140 | 11 | 1 |
| 3 tool | L1 (5 tool) | 100,0 | 33617 | 5425 | 3 | 0 |
| 3 tool | L2 (10 tool) | 33,3 | 54419 | 7763 | 3 | 0 |
| 3 tool | L3 (18 tool) | 33,3 | 44673 | 11372 | 3 | 0 |
| 3 tool | L4 (25 tool) | 66,7 | 33234 | 17037 | 3 | 0 |
| 3 tool | all (36 tool) | 33,3 | 41871 | 26659 | 3 | 0 |

### qwen3.5:2b-q8_0

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 100,0 | 17172 | 3328 | 12 | 0 |
| 2 tool | L2 (10 tool) | 90,0 | 17981 | 3898 | 10 | 2 |
| 2 tool | L3 (18 tool) | 75,0 | 25875 | 6454 | 12 | 0 |
| 2 tool | L4 (25 tool) | 50,0 | 28970 | 12299 | 10 | 2 |
| 2 tool | all (36 tool) | 72,7 | 24979 | 15116 | 11 | 1 |
| 3 tool | L1 (5 tool) | 100,0 | 24129 | 4192 | 3 | 0 |
| 3 tool | L2 (10 tool) | 100,0 | 34040 | 6383 | 3 | 0 |
| 3 tool | L3 (18 tool) | 100,0 | 25736 | 9226 | 3 | 0 |
| 3 tool | L4 (25 tool) | 100,0 | 33404 | 17105 | 3 | 0 |
| 3 tool | all (36 tool) | 100,0 | 34084 | 22568 | 3 | 0 |

### qwen3.5:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (5 tool) | 70,0 | 28448 | 3191 | 10 | 2 |
| 2 tool | L2 (10 tool) | 42,9 | 23077 | 3898 | 7 | 5 |
| 2 tool | L3 (18 tool) | 60,0 | 34473 | 5480 | 10 | 2 |
| 2 tool | L4 (25 tool) | 87,5 | 39766 | 11854 | 8 | 4 |
| 2 tool | all (36 tool) | 88,9 | 45605 | 16035 | 9 | 3 |
| 3 tool | L1 (5 tool) | 100,0 | 36057 | 5167 | 3 | 0 |
| 3 tool | L2 (10 tool) | 100,0 | 35634 | 6163 | 3 | 0 |
| 3 tool | L3 (18 tool) | 100,0 | 44454 | 9379 | 1 | 2 |
| 3 tool | L4 (25 tool) | 100,0 | 44059 | 16788 | 2 | 1 |
| 3 tool | all (36 tool) | 100,0 | 45279 | 22267 | 1 | 2 |
