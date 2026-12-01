#!/bin/bash
[ "$(hostname)" = husarion ] || { echo "!! questo script va lanciato sul robot (hostname husarion), non su $(hostname)"; exit 1; }
source ~/MCP/ollama-mcp-client/deploy/rosbot_env.sh
START=~/MCP/ollama-mcp-client/deploy/rosbot_start.sh
LLM="granite4:350m qwen3.5:4b-q4_K_M lfm2.5-thinking:1.2b-bf16 nemotron-3-nano:4b-q4_K_M"
export SELECTION_ONLY=1 OUT_DIR=~/benchmarks_look_around2 NOTE="rename look_around"
for m in $LLM; do
  batch="look_around2_$(echo "$m" | tr ':.' '--')"
  echo "===== $(date '+%F %T') $m batch $batch ====="
  for old in $(ollama list | awk 'NR>1{print $1}'); do ollama rm "$old"; done
  ollama pull "$m" || { echo "!! pull fallito: $m"; continue; }
  # inizializzazione del robot (ZED + action server); la memoria la controlla bench_matrix.sh con il margine dei run vecchi
  $START --backend llm --no-chat --skip-checks || { echo "!! init robot fallita: $m"; continue; }
  ~/MCP/ollama-mcp-client/deploy/bench_matrix.sh sweep --queries "medium id:see_en" \
    --backend llm --batch "$batch" --yes --no-send || echo "!! vecchio benchmark fallito: $m"
  ollama rm "$m"
done
$START --stop
echo "===== FINITO $(date '+%F %T') ====="
