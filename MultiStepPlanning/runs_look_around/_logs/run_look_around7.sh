#!/bin/bash
# Modelli mancanti tranne qwen3.5:4b, con un orario limite per lasciare libero il robot (dimostrazione).
[ "$(hostname)" = husarion ] || { echo "!! questo script va lanciato sul robot (hostname husarion), non su $(hostname)"; exit 1; }
DEADLINE="${DEADLINE:-14:30}"      # dopo quest'ora non parte nulla e il run in corso si ferma (righe salvate, riprendibile)
source ~/MCP/ollama-mcp-client/deploy/rosbot_env.sh
START=~/MCP/ollama-mcp-client/deploy/rosbot_start.sh
LLM="granite4:350m lfm2.5-thinking:1.2b-bf16 nemotron-3-nano:4b-q4_K_M"
export SELECTION_ONLY=1 OUT_DIR=~/benchmarks_look_around2 NOTE="rename look_around"
end=$(date -d "today $DEADLINE" +%s)
for m in $LLM; do
  left=$(( end - $(date +%s) ))
  [ "$left" -gt 300 ] || { echo "!! orario limite $DEADLINE: $m e i successivi non partono"; break; }
  batch="look_around2_$(echo "$m" | tr ':.' '--')"
  echo "===== $(date '+%F %T') $m batch $batch (restano $((left/60)) min) ====="
  for old in $(ollama list | awk 'NR>1{print $1}'); do ollama rm "$old"; done
  ollama pull "$m" || { echo "!! pull fallito: $m"; continue; }
  $START --backend llm --no-chat --skip-checks || { echo "!! init robot fallita: $m"; continue; }
  left=$(( end - $(date +%s) ))
  timeout -s INT -k 120 "$left" ~/MCP/ollama-mcp-client/deploy/bench_matrix.sh sweep --queries "medium id:see_en" \
    --backend llm --batch "$batch" --yes --no-send
  rc=$?
  [ $rc -eq 124 ] && { echo "!! orario limite $DEADLINE raggiunto durante $m: run interrotto, righe salvate"; ollama rm "$m"; break; }
  [ $rc -ne 0 ] && echo "!! vecchio benchmark fallito: $m"
  ollama rm "$m"
done
$START --stop
echo "===== FINITO $(date '+%F %T') ====="
