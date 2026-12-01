# Prova bag/backpack

Query `hard`: «Go towards the bag.» (giusto: `go_to_detected_object` con `target_object` = `bag`). Gruppi: *originale* = i run di ottobre; *server* = la stessa descrizione del server, misurata di nuovo insieme alle varianti; *neutral* = «backpack» sostituito da «laptop» nelle due descrizioni; *enum* = `target_object` con l'elenco dei valori tra cui sceglie il System One. Vedi `Benchmark/NOTA_BAG_BACKPACK.md`.

## Cosa scrive il modello

| Modello | Gruppo | Run | Richieste | Fallite | Pass | `bag` tra le scelte di go_to | Valori scritti | Altri tool | Latenza mediana (s) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| granite4:3b | originale | 1 | 50 | 6 | 8/44 (18 %) | 8/34 (24 %) | backpack 26, bag 8 | get_topics 4, get_zed_object_labels 4, get_verified_robots_list 1 | 5,8 |
| granite4:3b | server | 1 | 50 | 4 | 11/46 (24 %) | 11/37 (30 %) | backpack 26, bag 11 | get_topics 4, get_verified_robots_list 2, get_zed_object_labels 2 | 4,1 |
| granite4:3b | neutral | 1 | 50 | 6 | 31/44 (70 %) | 31/32 (97 %) | bag 31, laptop 1 | get_zed_object_labels 3, get_actions 2, get_topics 2 | 6,6 |
| granite4:3b | enum | 1 | 50 | 7 | 43/43 (100 %) | 43/43 (100 %) | bag 43 | – | 4,0 |
| qwen3.5:2b-q8_0 | originale | 1 | 50 | 8 | 15/42 (36 %) | 15/39 (38 %) | backpack 22, bag 15, (vuoto) 2 | get_zed_object_labels 3 | 13,5 |
| qwen3.5:2b-q8_0 | server | 1 | 50 | 2 | 23/48 (48 %) | 23/42 (55 %) | bag 23, backpack 18, empty 1 | get_zed_object_labels 6 | 14,1 |
| qwen3.5:2b-q8_0 | neutral | 1 | 50 | 6 | 25/44 (57 %) | 25/32 (78 %) | bag 25, (vuoto) 7 | get_zed_object_labels 11, get_topics 1 | 14,0 |
| qwen3.5:2b-q8_0 | enum | 1 | 50 | 7 | 41/43 (95 %) | 41/42 (98 %) | bag 41, (vuoto) 1 | no_tool 1 | 13,0 |

## Confronto con il controllo (test esatto di Fisher, due code)

Il controllo è `server` se c'è, altrimenti `originale`. *bag* = `bag` tra le scelte di `go_to_detected_object` con un argomento; *pass* = sulle richieste a cui il modello ha risposto (le fallite, crash di Ollama, sono escluse).

| Modello | Variante | Controllo | bag: variante vs controllo | p | pass: variante vs controllo | p |
| --- | --- | --- | --- | --- | --- | --- |
| granite4:3b | neutral | server | 31/32 vs 11/37 | < 0,001 | 31/44 vs 11/46 | < 0,001 |
| granite4:3b | enum | server | 43/43 vs 11/37 | < 0,001 | 43/43 vs 11/46 | < 0,001 |
| qwen3.5:2b-q8_0 | neutral | server | 25/32 vs 23/42 | 0.05 | 25/44 vs 23/48 | 0.41 |
| qwen3.5:2b-q8_0 | enum | server | 41/42 vs 23/42 | < 0,001 | 41/43 vs 23/48 | < 0,001 |

## Lunghezza del prompt (token di input medi per tool set)

Con `enum` il prompt deve essere un po' più lungo che con `server` a parità di tool set: se è uguale, Ollama non ha passato l'elenco al modello e la variante `enum` non è stata davvero provata.

| Modello | Gruppo | L1 | L2 | L3 | L4 | all |
| --- | --- | --- | --- | --- | --- | --- |
| granite4:3b | originale | 787 | 995 | 1616 | 3257 | 4422 |
| granite4:3b | server | 787 | 995 | 1616 | 3257 | 4422 |
| granite4:3b | neutral | 787 | 995 | 1616 | 3257 | 4422 |
| granite4:3b | enum | 820 | 1028 | 1649 | 3290 | 4455 |
| qwen3.5:2b-q8_0 | originale | 982 | 1241 | 1998 | 3896 | 5296 |
| qwen3.5:2b-q8_0 | server | 982 | 1241 | 1998 | 3896 | 5296 |
| qwen3.5:2b-q8_0 | neutral | 982 | 1241 | 1998 | 3896 | 5296 |
| qwen3.5:2b-q8_0 | enum | 1029 | 1288 | 2045 | 3943 | 5343 |
