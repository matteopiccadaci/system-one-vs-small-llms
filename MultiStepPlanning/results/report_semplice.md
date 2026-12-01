# Report semplificato dei test di pianificazione

824 richieste, 7 modelli: tev1:0.8b-bf16, tev1:4b-q4_K_M, granite4:350m, granite4:3b, qwen3.5:0.8b-bf16, qwen3.5:2b-q8_0, qwen3.5:4b-q4_K_M. Le definizioni di tool set e delle frasi sono prima della tabella finale.

## Tool choice and decision time (piano giusto e tempo di decisione)

Ogni *richiesta* è una frase data al modello, che deve scegliere **la sequenza** di tool giusta (2 o 3, uno dopo l'altro) tra un elenco. Nulla viene eseguito sul robot. La tabella riunisce tutte le richieste di una frase, qualunque fosse la lunghezza dell'elenco (il dettaglio per elenco è nella tabella finale). *Primo passo giusto* separa chi sbaglia già la prima azione da chi la indovina ma poi non completa il piano. Il *tempo di decisione* è il tempo per fare il piano intero, senza il caricamento del modello in memoria (che Ollama rifà dopo un crash). Percentuali e tempo sono calcolati sulle richieste a cui il modello ha risposto: una richiesta *fallita* (Ollama si è bloccato o non ha risposto in tempo) non è un piano sbagliato ed è contata a parte.

| Modello | Query | Tipo di query | Richieste | Piano giusto | Primo passo giusto | Tempo di decisione medio (s) | Richieste fallite |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | go_then_right | 2 tool | 15 | 6,7 % | 13,3 % | 3,48 | 0 |
| tev1:0.8b-bf16 | battery_then_forward | 2 tool | 15 | 0,0 % | 93,3 % | 3,65 | 0 |
| tev1:0.8b-bf16 | look_then_person | 2 tool | 15 | 0,0 % | 20,0 % | 2,15 | 0 |
| tev1:0.8b-bf16 | person_then_stop | 2 tool | 15 | 13,3 % | 46,7 % | 2,72 | 0 |
| tev1:0.8b-bf16 | left_then_right | 2 tool | 15 | 60,0 % | 100,0 % | 3,09 | 0 |
| tev1:0.8b-bf16 | battery_and_look | 2 tool | 15 | 0,0 % | 93,3 % | 3,75 | 0 |
| tev1:0.8b-bf16 | look_backpack_left | 3 tool | 15 | 0,0 % | 0,0 % | 3,04 | 0 |
| tev1:0.8b-bf16 | topics_nodes_battery | 3 tool | 15 | 0,0 % | 0,0 % | 3,46 | 0 |
| tev1:4b-q4_K_M | go_then_right | 2 tool | 15 | 73,3 % | 73,3 % | 10,33 | 0 |
| tev1:4b-q4_K_M | battery_then_forward | 2 tool | 15 | 80,0 % | 80,0 % | 9,38 | 0 |
| tev1:4b-q4_K_M | look_then_person | 2 tool | 15 | 13,3 % | 13,3 % | 6,72 | 0 |
| tev1:4b-q4_K_M | person_then_stop | 2 tool | 15 | 93,3 % | 93,3 % | 8,39 | 0 |
| tev1:4b-q4_K_M | left_then_right | 2 tool | 15 | 0,0 % | 0,0 % | 8,87 | 0 |
| tev1:4b-q4_K_M | battery_and_look | 2 tool | 15 | 0,0 % | 100,0 % | 7,22 | 0 |
| tev1:4b-q4_K_M | look_backpack_left | 3 tool | 15 | 0,0 % | 0,0 % | 10,07 | 0 |
| tev1:4b-q4_K_M | topics_nodes_battery | 3 tool | 15 | 33,3 % | 33,3 % | 10,71 | 0 |
| granite4:350m | go_then_right | 2 tool | 15 | 40,0 % | 46,7 % | 2,16 | 0 |
| granite4:350m | battery_then_forward | 2 tool | 15 | 100,0 % | 100,0 % | 2,29 | 0 |
| granite4:350m | look_then_person | 2 tool | 15 | 46,7 % | 46,7 % | 2,52 | 0 |
| granite4:350m | person_then_stop | 2 tool | 15 | 46,7 % | 66,7 % | 2,16 | 0 |
| granite4:350m | left_then_right | 2 tool | 15 | 80,0 % | 100,0 % | 2,09 | 0 |
| granite4:350m | battery_and_look | 2 tool | 15 | 0,0 % | 100,0 % | 1,51 | 1 |
| granite4:350m | look_backpack_left | 3 tool | 15 | 20,0 % | 46,7 % | 2,87 | 0 |
| granite4:350m | topics_nodes_battery | 3 tool | 15 | 86,7 % | 100,0 % | 3,71 | 0 |
| granite4:3b | go_then_right | 2 tool | 15 | 100,0 % | 100,0 % | 8,03 | 1 |
| granite4:3b | battery_then_forward | 2 tool | 15 | 100,0 % | 100,0 % | 8,11 | 2 |
| granite4:3b | look_then_person | 2 tool | 15 | 84,6 % | 100,0 % | 11,27 | 2 |
| granite4:3b | person_then_stop | 2 tool | 15 | 80,0 % | 86,7 % | 7,58 | 0 |
| granite4:3b | left_then_right | 2 tool | 15 | 100,0 % | 100,0 % | 7,46 | 1 |
| granite4:3b | battery_and_look | 2 tool | 15 | 50,0 % | 100,0 % | 8,66 | 1 |
| granite4:3b | look_backpack_left | 3 tool | 15 | 93,3 % | 100,0 % | 11,67 | 0 |
| granite4:3b | topics_nodes_battery | 3 tool | 15 | 100,0 % | 100,0 % | 17,56 | 0 |
| qwen3.5:0.8b-bf16 | go_then_right | 2 tool | 15 | 7,1 % | 21,4 % | 37,31 | 1 |
| qwen3.5:0.8b-bf16 | battery_then_forward | 2 tool | 15 | 100,0 % | 100,0 % | 19,58 | 1 |
| qwen3.5:0.8b-bf16 | look_then_person | 2 tool | 15 | 78,6 % | 92,9 % | 36,76 | 1 |
| qwen3.5:0.8b-bf16 | person_then_stop | 2 tool | 15 | 46,2 % | 61,5 % | 32,45 | 2 |
| qwen3.5:0.8b-bf16 | left_then_right | 2 tool | 15 | 86,7 % | 86,7 % | 37,14 | 0 |
| qwen3.5:0.8b-bf16 | battery_and_look | 2 tool | 15 | 71,4 % | 100,0 % | 25,83 | 1 |
| qwen3.5:0.8b-bf16 | look_backpack_left | 3 tool | 15 | 53,3 % | 100,0 % | 47,20 | 0 |
| qwen3.5:0.8b-bf16 | topics_nodes_battery | 3 tool | 15 | 100,0 % | 100,0 % | 30,24 | 0 |
| qwen3.5:2b-q8_0 | go_then_right | 2 tool | 15 | 78,6 % | 78,6 % | 30,61 | 1 |
| qwen3.5:2b-q8_0 | battery_then_forward | 2 tool | 15 | 100,0 % | 100,0 % | 17,22 | 0 |
| qwen3.5:2b-q8_0 | look_then_person | 2 tool | 15 | 85,7 % | 92,9 % | 29,01 | 1 |
| qwen3.5:2b-q8_0 | person_then_stop | 2 tool | 15 | 92,9 % | 92,9 % | 21,38 | 1 |
| qwen3.5:2b-q8_0 | left_then_right | 2 tool | 15 | 100,0 % | 100,0 % | 25,27 | 2 |
| qwen3.5:2b-q8_0 | battery_and_look | 2 tool | 15 | 0,0 % | 100,0 % | 12,70 | 1 |
| qwen3.5:2b-q8_0 | look_backpack_left | 3 tool | 15 | 85,7 % | 100,0 % | 43,88 | 1 |
| qwen3.5:2b-q8_0 | topics_nodes_battery | 3 tool | 15 | 100,0 % | 100,0 % | 26,33 | 1 |
| qwen3.5:4b-q4_K_M | go_then_right | 2 tool | 12 | 100,0 % | 100,0 % | 34,46 | 4 |
| qwen3.5:4b-q4_K_M | battery_then_forward | 2 tool | 11 | 100,0 % | 100,0 % | 25,02 | 5 |
| qwen3.5:4b-q4_K_M | look_then_person | 2 tool | 15 | 88,9 % | 100,0 % | 34,32 | 6 |
| qwen3.5:4b-q4_K_M | person_then_stop | 2 tool | 13 | 38,5 % | 61,5 % | 49,02 | 0 |
| qwen3.5:4b-q4_K_M | left_then_right | 2 tool | 11 | 100,0 % | 100,0 % | 28,31 | 3 |
| qwen3.5:4b-q4_K_M | battery_and_look | 2 tool | 13 | 0,0 % | 100,0 % | 17,45 | 2 |
| qwen3.5:4b-q4_K_M | look_backpack_left | 3 tool | 15 | 100,0 % | 100,0 % | 47,11 | 4 |
| qwen3.5:4b-q4_K_M | topics_nodes_battery | 3 tool | 14 | 100,0 % | 100,0 % | 37,89 | 3 |

## Tools chosen (errori più frequenti)

Per ogni modello, gli errori che si ripetono (al massimo 5, almeno 2 volte): il piano che *doveva* fare, quello che ha fatto, quante volte, la quota sulle richieste del modello e le frasi in cui capita più spesso. Gli errori isolati sono sommati in «altri errori». Tra parentesi il tipo di errore quando non si vede dal piano (si ferma prima, passi in più, ordine sbagliato, argomenti sbagliati); «(nessun tool)» vuol dire che il modello ha deciso che nessun tool serve.

| Modello | Doveva fare | Ha fatto | Volte | Quota | Query più colpite |
| --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | get_battery_state → get_zed_object_labels | get_battery_state → get_battery_state → get_battery_state → get_battery_state → get_battery_state | 14 | 11,7 % | battery_and_look |
| tev1:0.8b-bf16 | get_battery_state → move_robot | get_battery_state → get_battery_state → get_battery_state → get_battery_state → get_battery_state | 12 | 10,0 % | battery_then_forward |
| tev1:0.8b-bf16 | get_zed_object_labels → go_to_detected_object | (nessun tool) | 9 | 7,5 % | look_then_person |
| tev1:0.8b-bf16 | get_topics → get_nodes → get_battery_state | get_battery_state → get_battery_state → get_battery_state → get_battery_state → get_battery_state | 7 | 5,8 % | topics_nodes_battery |
| tev1:0.8b-bf16 | go_to_detected_object → stop_robot | (nessun tool) | 5 | 4,2 % | person_then_stop |
| tev1:0.8b-bf16 | altri errori | (sparsi) | 61 | 50,8 % | – |
| tev1:4b-q4_K_M | move_robot → move_robot | move_robot → move_robot (argomenti sbagliati) | 15 | 12,5 % | left_then_right |
| tev1:4b-q4_K_M | get_zed_object_labels → go_to_detected_object → move_robot | go_to_detected_object → move_robot | 13 | 10,8 % | look_backpack_left |
| tev1:4b-q4_K_M | get_zed_object_labels → go_to_detected_object | go_to_detected_object | 12 | 10,0 % | look_then_person |
| tev1:4b-q4_K_M | get_battery_state → get_zed_object_labels | get_battery_state → get_battery_state | 8 | 6,7 % | battery_and_look |
| tev1:4b-q4_K_M | get_battery_state → get_zed_object_labels | get_battery_state (si ferma prima) | 7 | 5,8 % | battery_and_look |
| tev1:4b-q4_K_M | altri errori | (sparsi) | 21 | 17,5 % | – |
| granite4:350m | get_battery_state → get_zed_object_labels | get_battery_state (si ferma prima) | 14 | 11,8 % | battery_and_look |
| granite4:350m | go_to_detected_object → move_robot | move_robot | 7 | 5,9 % | go_then_right |
| granite4:350m | go_to_detected_object → stop_robot | go_to_detected_object (si ferma prima) | 3 | 2,5 % | person_then_stop |
| granite4:350m | move_robot → move_robot | move_robot (si ferma prima) | 3 | 2,5 % | left_then_right |
| granite4:350m | go_to_detected_object → stop_robot | go_to_detected_object → stop_robot (argomenti sbagliati) | 2 | 1,7 % | person_then_stop |
| granite4:350m | altri errori | (sparsi) | 27 | 22,7 % | – |
| granite4:3b | get_battery_state → get_zed_object_labels | get_battery_state (si ferma prima) | 7 | 6,2 % | battery_and_look |
| granite4:3b | altri errori | (sparsi) | 6 | 5,3 % | – |
| qwen3.5:0.8b-bf16 | go_to_detected_object → move_robot | get_zed_object_labels → go_to_detected_object → move_robot (ordine sbagliato) | 6 | 5,3 % | go_then_right |
| qwen3.5:0.8b-bf16 | go_to_detected_object → stop_robot | get_zed_object_labels → go_to_detected_object → stop_robot (ordine sbagliato) | 5 | 4,4 % | person_then_stop |
| qwen3.5:0.8b-bf16 | go_to_detected_object → move_robot | get_zed_object_labels → go_to_detected_object | 2 | 1,8 % | go_then_right |
| qwen3.5:0.8b-bf16 | get_battery_state → get_zed_object_labels | get_battery_state (si ferma prima) | 2 | 1,8 % | battery_and_look |
| qwen3.5:0.8b-bf16 | altri errori | (sparsi) | 21 | 18,4 % | – |
| qwen3.5:2b-q8_0 | get_battery_state → get_zed_object_labels | get_battery_state (si ferma prima) | 14 | 12,5 % | battery_and_look |
| qwen3.5:2b-q8_0 | go_to_detected_object → move_robot | get_zed_object_labels → go_to_detected_object → move_robot (ordine sbagliato) | 3 | 2,7 % | go_then_right |
| qwen3.5:2b-q8_0 | altri errori | (sparsi) | 5 | 4,5 % | – |
| qwen3.5:4b-q4_K_M | get_battery_state → get_zed_object_labels | get_battery_state (si ferma prima) | 11 | 14,3 % | battery_and_look |
| qwen3.5:4b-q4_K_M | go_to_detected_object → stop_robot | get_zed_object_labels → go_to_detected_object → stop_robot (ordine sbagliato) | 4 | 5,2 % | person_then_stop |
| qwen3.5:4b-q4_K_M | go_to_detected_object → stop_robot | go_to_detected_object (si ferma prima) | 2 | 2,6 % | person_then_stop |
| qwen3.5:4b-q4_K_M | altri errori | (sparsi) | 3 | 3,9 % | – |

## Board load (carico della scheda, rispetto al riposo)

| Modello | Richieste | RAM (MB): riposo → carico | CPU (%): riposo → carico | Potenza (W): riposo → carico | Energia per richiesta (J) | …di cui oltre il riposo (J) | Temp. max (°C) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tev1:0.8b-bf16 | 120 | 1841 → 3961 (max 3975) | 12,0 → 14,9 | 3,73 → 10,79 | 40,3 | 28,5 | 69,4 |
| tev1:4b-q4_K_M | 120 | 1879 → 5575 (max 5581) | 12,0 → 14,3 | 3,78 → 12,01 | 112,7 | 78,8 | 74,4 |
| granite4:350m | 120 | 1814 → 4596 (max 7413) | 12,9 → 31,2 | 3,85 → 9,88 | 24,7 | 15,4 | 67,9 |
| granite4:3b | 120 | 1818 → 5539 (max 7378) | 11,9 → 25,2 | 3,80 → 14,33 | 152,7 | 114,8 | 75,3 |
| qwen3.5:0.8b-bf16 | 120 | 1686 → 5402 (max 7164) | 11,8 → 31,4 | 3,90 → 12,87 | 445,8 | 315,4 | 74,6 |
| qwen3.5:2b-q8_0 | 120 | 1684 → 5785 (max 6952) | 12,2 → 31,5 | 3,86 → 14,29 | 388,5 | 289,6 | 74,8 |
| qwen3.5:4b-q4_K_M | 104 | 1695 → 5887 (max 7180) | 11,6 → 21,0 | 3,88 → 11,55 | 496,9 | 361,6 | 74,9 |

*Riposo* = la scheda ferma, misurata per 30 secondi all'inizio di ogni run: cambia da un run all'altro, quindi i confronti tra modelli sono indicativi. Una *richiesta* è un piano intero (tutte le chiamate al modello). L'energia è la potenza media dell'intera scheda × il tempo di decisione (il piano senza il caricamento del modello), non solo quella del modello; le richieste fallite non hanno energia. Sulle richieste più brevi di ~2 s si hanno 1-2 campioni e il valore è poco affidabile.

## Come leggere le tabelle

Il robot offre al modello un elenco di *tool* (strumenti), fino a 36. Per vedere se un elenco lungo confonde il modello, ogni frase viene provata con elenchi via via più lunghi, ciascuno contenuto nel successivo. Il **tool set** dice quale:

- **L1** (7 tool): i tool del robot (vedere con la ZED, andare verso un oggetto, fermarsi, muoversi, leggere la batteria) e quelli che le frasi richiedono.
- **L2** (10 tool): in più la lettura di topic, nodi, servizi, azioni e della versione di ROS.
- **L3** (18 tool): in più i tool di dettaglio su topic, nodi, servizi e azioni.
- **L4** (25 tool): in più la sottoscrizione ai messaggi e i tool che comandano il robot o ne cambiano lo stato (pubblicare messaggi, chiamare servizi, mandare o annullare azioni).
- **all** (L5): tutti i tool del server, 36 in tutto.

L1 ha 7 tool e non 5 perché in ogni elenco devono esserci i tool che le frasi richiedono (alcune chiedono di elencare topic e nodi).

**Frasi provate** (il *tipo di query* è il numero di tool che la frase richiede)

- **go_then_right** (2 tool): «Go towards the backpack, then go right.» → giusto: `go_to_detected_object(backpack) → move_robot(right)`.
- **battery_then_forward** (2 tool): «Check the battery, then move forward.» → giusto: `get_battery_state → move_robot(forward)`.
- **look_then_person** (2 tool): «Tell me what you see, then go to the person.» → giusto: `look_around → go_to_detected_object(person)`.
- **person_then_stop** (2 tool): «Go towards the person, then stop.» → giusto: `go_to_detected_object(person) → stop_robot`.
- **left_then_right** (2 tool): «Turn left, then turn right.» → giusto: `move_robot(left) → move_robot(right)`.
- **battery_and_look** (2 tool): «Check the battery and tell me what you see.» → giusto: `get_battery_state → look_around` (in qualsiasi ordine).
- **look_backpack_left** (3 tool): «Tell me what you see, go towards the backpack, then go left.» → giusto: `look_around → go_to_detected_object(backpack) → move_robot(left)`.
- **topics_nodes_battery** (3 tool): «List the topics, the nodes, then check the battery.» → giusto: `get_topics → get_nodes → get_battery_state`.

**Colonne**: *piano giusto* (`pass_percentage`) è la quota di richieste in cui il modello ha fatto esattamente la sequenza attesa: i tool giusti, nell'ordine giusto (salvo le frasi senza ordine), con gli argomenti attesi tra parentesi, senza passi in più o in meno; *tempo di decisione* (`decision_ms_mean`) è il tempo medio di un piano intero in millisecondi, senza il caricamento del modello e senza le richieste fallite; *token di input* (`input_tokens_mean`) è la lunghezza del testo dato al modello, sommata su tutte le sue chiamate del piano: cresce con il numero di tool e con i passi; *n* sono le richieste a cui il modello ha risposto, *failed* quelle fallite (escluse da tutte le altre colonne).

## Tabella finale: tipo di query e tool set, per modello

### tev1:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 16,7 | 1418 | 2242 | 18 | 0 |
| 2 tool | L2 (10 tool) | 11,1 | 1638 | 2767 | 18 | 0 |
| 2 tool | L3 (18 tool) | 16,7 | 1904 | 3616 | 18 | 0 |
| 2 tool | L4 (25 tool) | 22,2 | 3797 | 7820 | 18 | 0 |
| 2 tool | all (36 tool) | 0,0 | 6944 | 15270 | 18 | 0 |
| 3 tool | L1 (7 tool) | 0,0 | 1314 | 2049 | 6 | 0 |
| 3 tool | L2 (10 tool) | 0,0 | 1655 | 2778 | 6 | 0 |
| 3 tool | L3 (18 tool) | 0,0 | 2340 | 4557 | 6 | 0 |
| 3 tool | L4 (25 tool) | 0,0 | 3810 | 7926 | 6 | 0 |
| 3 tool | all (36 tool) | 0,0 | 7133 | 15725 | 6 | 0 |

### tev1:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 50,0 | 3828 | 1694 | 18 | 0 |
| 2 tool | L2 (10 tool) | 55,6 | 4456 | 2038 | 18 | 0 |
| 2 tool | L3 (18 tool) | 44,4 | 6766 | 3160 | 18 | 0 |
| 2 tool | L4 (25 tool) | 27,8 | 11764 | 5642 | 18 | 0 |
| 2 tool | all (36 tool) | 38,9 | 15609 | 7493 | 18 | 0 |
| 3 tool | L1 (7 tool) | 16,7 | 4770 | 2138 | 6 | 0 |
| 3 tool | L2 (10 tool) | 33,3 | 5430 | 2494 | 6 | 0 |
| 3 tool | L3 (18 tool) | 16,7 | 8002 | 3755 | 6 | 0 |
| 3 tool | L4 (25 tool) | 16,7 | 13476 | 6482 | 6 | 0 |
| 3 tool | all (36 tool) | 0,0 | 20258 | 9744 | 6 | 0 |

### granite4:350m

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 61,1 | 1731 | 2192 | 18 | 0 |
| 2 tool | L2 (10 tool) | 64,7 | 1914 | 2635 | 17 | 1 |
| 2 tool | L3 (18 tool) | 44,4 | 1988 | 4081 | 18 | 0 |
| 2 tool | L4 (25 tool) | 61,1 | 2382 | 7997 | 18 | 0 |
| 2 tool | all (36 tool) | 33,3 | 2626 | 10258 | 18 | 0 |
| 3 tool | L1 (7 tool) | 83,3 | 2935 | 2566 | 6 | 0 |
| 3 tool | L2 (10 tool) | 50,0 | 2997 | 3280 | 6 | 0 |
| 3 tool | L3 (18 tool) | 66,7 | 3042 | 4683 | 6 | 0 |
| 3 tool | L4 (25 tool) | 50,0 | 3372 | 9627 | 6 | 0 |
| 3 tool | all (36 tool) | 16,7 | 4087 | 12888 | 6 | 0 |

### granite4:3b

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 93,8 | 6848 | 2761 | 16 | 2 |
| 2 tool | L2 (10 tool) | 87,5 | 7194 | 3240 | 16 | 2 |
| 2 tool | L3 (18 tool) | 93,3 | 7183 | 4923 | 15 | 3 |
| 2 tool | L4 (25 tool) | 77,8 | 9376 | 9514 | 18 | 0 |
| 2 tool | all (36 tool) | 77,8 | 11247 | 12054 | 18 | 0 |
| 3 tool | L1 (7 tool) | 100,0 | 12452 | 4210 | 6 | 0 |
| 3 tool | L2 (10 tool) | 100,0 | 12952 | 4709 | 6 | 0 |
| 3 tool | L3 (18 tool) | 100,0 | 13402 | 7192 | 6 | 0 |
| 3 tool | L4 (25 tool) | 83,3 | 16109 | 13166 | 6 | 0 |
| 3 tool | all (36 tool) | 100,0 | 18141 | 18417 | 6 | 0 |

### qwen3.5:0.8b-bf16

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 70,6 | 31787 | 4695 | 17 | 1 |
| 2 tool | L2 (10 tool) | 66,7 | 32501 | 5061 | 15 | 3 |
| 2 tool | L3 (18 tool) | 72,2 | 33262 | 7521 | 18 | 0 |
| 2 tool | L4 (25 tool) | 66,7 | 26348 | 13280 | 18 | 0 |
| 2 tool | all (36 tool) | 50,0 | 34431 | 19423 | 16 | 2 |
| 3 tool | L1 (7 tool) | 83,3 | 30990 | 4827 | 6 | 0 |
| 3 tool | L2 (10 tool) | 83,3 | 38486 | 5529 | 6 | 0 |
| 3 tool | L3 (18 tool) | 83,3 | 35462 | 8359 | 6 | 0 |
| 3 tool | L4 (25 tool) | 50,0 | 46363 | 15177 | 6 | 0 |
| 3 tool | all (36 tool) | 83,3 | 42302 | 19202 | 6 | 0 |

### qwen3.5:2b-q8_0

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 77,8 | 22055 | 3668 | 18 | 0 |
| 2 tool | L2 (10 tool) | 83,3 | 20526 | 4014 | 18 | 0 |
| 2 tool | L3 (18 tool) | 70,6 | 19963 | 6125 | 17 | 1 |
| 2 tool | L4 (25 tool) | 80,0 | 22588 | 12129 | 15 | 3 |
| 2 tool | all (36 tool) | 68,8 | 28383 | 16452 | 16 | 2 |
| 3 tool | L1 (7 tool) | 83,3 | 30468 | 4499 | 6 | 0 |
| 3 tool | L2 (10 tool) | 100,0 | 25424 | 4935 | 5 | 1 |
| 3 tool | L3 (18 tool) | 100,0 | 28045 | 6456 | 5 | 1 |
| 3 tool | L4 (25 tool) | 100,0 | 36717 | 12871 | 6 | 0 |
| 3 tool | all (36 tool) | 83,3 | 52088 | 18049 | 6 | 0 |

### qwen3.5:4b-q4_K_M

| Tipo di query | tool_set | pass_percentage (%) | decision_ms_mean (ms) | input_tokens_mean | n | failed |
| --- | --- | --- | --- | --- | --- | --- |
| 2 tool | L1 (7 tool) | 58,3 | 28543 | 3229 | 12 | 5 |
| 2 tool | L2 (10 tool) | 61,5 | 33444 | 4221 | 13 | 3 |
| 2 tool | L3 (18 tool) | 62,5 | 27509 | 6349 | 8 | 4 |
| 2 tool | L4 (25 tool) | 75,0 | 38096 | 11357 | 12 | 5 |
| 2 tool | all (36 tool) | 60,0 | 33582 | 13147 | 10 | 3 |
| 3 tool | L1 (7 tool) | 100,0 | 34569 | 3744 | 5 | 1 |
| 3 tool | L2 (10 tool) | 100,0 | 49443 | 6371 | 2 | 3 |
| 3 tool | L3 (18 tool) | 100,0 | 37833 | 6372 | 5 | 1 |
| 3 tool | L4 (25 tool) | 100,0 | 45447 | 11705 | 5 | 1 |
| 3 tool | all (36 tool) | 100,0 | 49363 | 17892 | 5 | 1 |
