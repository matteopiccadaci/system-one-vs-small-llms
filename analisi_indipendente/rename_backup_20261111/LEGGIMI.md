# Backup del rename dell'11/11/2026: da conservare

Copia dei file **prima** del rename `get_zed_object_labels` → `look_around` dell'11/11. Era in
`Ricerca/.rename_backup_20261111/` (cartella nascosta); spostata qui il 30/11. Non è codice da usare: è l'unica prova
di che cosa sia cambiato nel testo del tool.

Il confronto con i file attuali (30/11) dà:

- `System One ROS2/MCP/ros-mcp-server/ros_mcp/tools/rosbot.py`: cambiano solo 3 righe. Sono il nome della funzione, la
  riga di esempio della descrizione (`get_zed_object_labels()` → `look_around()`) e `ToolAnnotations(title=...)`
  ("Get ZED Object Labels" → "Look Around");
- `MultiStepPlanning/bench_data/tool_specs.json`: cambiano solo `name` e la riga di esempio della descrizione; gli altri
  35 tool sono identici.

Chiude il dubbio di `REPORT.md` §1.3: la descrizione del tool è identica a parte l'esempio.
