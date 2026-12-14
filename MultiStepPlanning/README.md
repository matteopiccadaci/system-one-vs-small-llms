# MultiStepPlanning

System One e LLM sono in grado di **pianificare** una richiesta che richiede due o tre tool di fila, come
"Go towards the backpack, then go right."? Non conta se il robot si muove: si guarda solo la sequenza di tool (e dei
loro argomenti) che il modello decide.

Nato il 29/10/2026 come copia di `System One ROS2/MCP/ollama-mcp-client` (430 test, stessi moduli). Il progetto
originale non è toccato e i suoi risultati restano legati al suo codice. Dal 30/11 la cartella sta dentro
`System One ROS2/` (prima era accanto); sul robot resta `~/MultiStepPlanning/`.

Dati: `runs/` (9/11, nome vecchio `get_zed_object_labels`) → `results/`; `runs_look_around/` (11-16/11, nome nuovo,
5 query) → `results_look_around/`; `runs_look_around_scartati/` (esclusi, con `LEGGIMI.txt`); `runs_t1a/` (26/11,
test T1-A+: 4 System One + 7 LLM, nome nuovo, condizioni omogenee; non ancora analizzato). Stato di ogni cartella:
`../LEGGIMI.md`; i report superati sono stati eliminati il 30/11.

## Cosa fa

- **Nessun robot, ZED o ROS.** I 36 tool del server MCP sono salvati in `bench_data/tool_specs.json`
  (`tool_snapshot.py`) con nomi, descrizioni e schemi veri. I tool "girano" su `mock_tools.py`, che risponde subito con
  risultati verosimili e fissi. Serve solo Ollama con **un modello installato** (System One o LLM: il runner chiede a
  Ollama di che tipo è).
- **Stessi livelli di tool del test a scelta singola:** L1, L2 (10), L3 (18), L4 (25), all (36). Ogni livello contiene
  anche i tool che le frasi richiedono, quindi con le 8 frasi L1 ha 7 tool (i 5 del robot più `get_topics` e
  `get_nodes`). Ordine dei tool mescolato a ogni richiesta (`--tool-order shuffle`, il predefinito).
- **Stessa richiesta, a parole, per i due tipi di modello** (`plan_prompts.py`, nessun tool è nominato):
  - System One: "Select the next robot tool or action to execute…, taking into account the actions already done.
    Choose 'no_tool' when everything the user asked has been done…". La domanda si ripete dopo ogni passo con
    `Actions already done: 1. …` nello `state`; il primo passo è identico al test a scelta singola.
  - LLM: il prompt del primo benchmark più "a request may need several tool calls, one after the other…". Ogni tool
    chiesto è registrato, "eseguito" dal finto e il risultato torna nella conversazione. Più tool in una sola risposta
    sono registrati tutti, in ordine.
  - Il piano finisce quando il modello sceglie `no_tool` / risponde senza tool, o dopo `--max-steps` (5, uguale per
    tutti).
- **Test corto di proposito:** niente controllo del determinismo e niente query `ext`. 8 frasi da 2-3 tool
  (`bench_data/plan_queries.json`), 3 ripetizioni per frase e livello (`-n`): 120 richieste per modello.
- **Carico della scheda come nel primo benchmark:** tegrastats registra per tutta la corsa, con 30 s di riposo
  (baseline) all'inizio e 5 s di pausa tra le richieste. Se tegrastats non parte la corsa si ferma, a meno di
  `--no-tegrastats`. `--max-temp` aspetta che la scheda si raffreddi prima di ogni richiesta.

## Come si giudica un piano

Un piano è giusto (`passed`) se ha **esattamente** i passi attesi: tool giusto a ogni passo, nell'ordine (se la query è
`ordered`) e con gli argomenti attesi. Un passo in più o in meno lo rende sbagliato. Gli errori (`error_class`):
`too_short` (si ferma prima), `too_long` (continua dopo la fine), `wrong_order`, `wrong_args`, `wrong_tool`,
`no_tool`, `not_in_set` (tool non mostrato al modello), `unknown_tool`, `request_failed`. Altre colonne utili in
`plans.csv`: `first_ok` (primo passo giusto), `repeated` (passo identico a uno precedente), `first_s` (tempo al primo
passo), `stop_s` (la chiamata che chiude il piano), `model_calls`, i token.

## Come si lancia

Sul robot, con Ollama che ha **un solo** modello (altrimenti rifiuta):

```bash
cd ~/MultiStepPlanning
~/MCP/.venv/bin/python bench_plan.py --check-model              # il modello c'è ed è adatto?
~/MCP/.venv/bin/python bench_plan.py -n 1 --tool-set L1 all     # prova breve
~/MCP/.venv/bin/python bench_plan.py                            # tutte le query, 5 livelli, 3 ripetizioni
~/MCP/.venv/bin/python bench_plan.py --resume runs/<cartella>   # riprende (stessi argomenti)
```

Opzioni per gli LLM: `--num-ctx` (8192), `--temperature`, `--model-seed`, `--num-predict`, `--request-timeout` (secondi per
UNA risposta: per i thinking conviene 120-300).

Il risultato è in `runs/<data>_<s1|llm>_<modello>/` (`plans.csv`, `tegrastats.log` e `run.json`, con la tabella
riassuntiva). Una richiesta fallita è una riga con l'errore, non ferma la corsa; un'interruzione (Ctrl+C, SSH caduta,
kill) lascia le righe già misurate e la corsa si riprende.

Tempi, a stima (8 frasi × 5 livelli × 3 = 120 richieste, più 10 minuti di pause): un System One fa 4-6 domande per
piano, quindi da circa 30 minuti a un'ora; un LLM che non ragiona a lungo è simile; un thinking come `lfm2.5` (~40 s a
risposta, 3-4 risposte per piano) arriva a 4-5 ore. Con `-n 2` si toglie un terzo.

## Report

Gli stessi due report del benchmark a scelta singola, copiati in `analysis/` e adattati ai piani:

```bash
python3 analysis/bench_report_simple.py --runs runs     # analizza runs/ e scrive results/report.md e report_semplice.md
python3 analysis/bench_analyze.py --runs runs --out results   # solo il report completo (e i CSV)
```

- `results/report.md` (completo): corse, sweep per numero di tool, come sbagliano, piano giusto e latenza per frase e
  livello, piani fatti, carico della scheda. In più rispetto all'originale: primo passo giusto e passi fatti.
- `results/report_semplice.md`: piano giusto e latenza per frase, errori più frequenti (piano atteso → piano fatto, con
  il tipo di errore), carico della scheda rispetto al riposo, glossario con le 8 frasi e il piano atteso, tabella finale
  per modello con tipo di query (2 o 3 tool) × tool set. Accetta `--merge VECCHIO=NUOVO` e `--exclude MODELLO`.
- In tutti e due, una richiesta fallita (`request_failed`: Ollama si è bloccato o non ha risposto in tempo) non è un
  piano sbagliato: è esclusa da piano giusto, primo passo giusto, intervalli, tempi e token, e contata a parte
  (`failed`).

Le colonne di `plans.csv` hanno i nomi del primo benchmark dove il significato è lo stesso (`pass`, `latency_ms`,
`tools_count`...); `expected_tool` e `selected_tool` contengono piani (`a>b`).

## Query

`bench_data/plan_queries.json`, 8 frasi in inglese (più l'originale in italiano della prima, nascosta):

| id | Frase | Piano atteso |
| --- | --- | --- |
| `go_then_right` | Go towards the backpack, then go right. | `go_to_detected_object(backpack)` → `move_robot(right)` |
| `battery_then_forward` | Check the battery, then move forward. | `get_battery_state` → `move_robot(forward)` |
| `look_then_person` | Tell me what you see, then go to the person. | `look_around` → `go_to_detected_object(person)` |
| `person_then_stop` | Go towards the person, then stop. | `go_to_detected_object(person)` → `stop_robot` |
| `left_then_right` | Turn left, then turn right. | `move_robot(left)` → `move_robot(right)` |
| `battery_and_look` | Check the battery and tell me what you see. | `get_battery_state`, `look_around` in qualsiasi ordine |
| `look_backpack_left` | Tell me what you see, go towards the backpack, then go left. | `look_around` → `go_to_detected_object(backpack)` → `move_robot(left)` |
| `topics_nodes_battery` | List the topics, the nodes, then check the battery. | `get_topics` → `get_nodes` → `get_battery_state` |

Per ogni query i passi attesi, ognuno con i tool giusti (`tools`, il primo è il
principale) e gli argomenti attesi (`args`, controllati quando il modello sceglie il tool principale). `"ordered": false`
per richieste senza ordine ("controlla la batteria e dimmi cosa vedi"). Le query in italiano (`lang: it`) restano
nascoste, si lanciano con `--query-lang it` o per id.

## Sviluppo

```bash
python3 -m venv .venv && .venv/bin/pip install mcp httpx rich pytest pytest-asyncio ruff
.venv/bin/python -m pytest -q       # 29 test sono saltati: confrontano il codice con ros-mcp-server, assente qui
python tool_snapshot.py --server-dir /percorso/di/ros-mcp-server   # rifà i tool dal server (per esempio se cambiano)
```

File nuovi: `bench_plan.py` (runner), `plan_agents.py` (i due pianificatori), `plan_queries.py` (query e giudizio),
`plan_prompts.py`, `mock_tools.py`, `tool_snapshot.py`, `bench_data/plan_queries.json`, `bench_data/tool_specs.json`,
`analysis/` (i due report del primo benchmark, adattati, con i loro test).
Gli altri moduli sono quelli del client originale e `bench.py` fornisce funzioni al runner (programma delle richieste,
ripresa, impronte). Non ci sono più gli script di `deploy/` (avvio del robot e catena `bench_matrix.sh` /
`bench_models.sh`) né i loro test.

## Da sapere

- Il System One non vede i risultati dei tool, solo l'elenco delle azioni già fatte; l'LLM vede i risultati finti.
- La chiamata che chiude il piano, per un LLM, scrive anche un testo: con un thinking può durare minuti (`stop_s`).
- I risultati dei tool sono fissi e uguali per tutti i modelli (`mock_tools.py`).
- Un solo modello alla volta in Ollama: per più modelli di fila serve un giro di `ollama rm` / `ollama pull`
  (non ancora scritto per questo progetto).
