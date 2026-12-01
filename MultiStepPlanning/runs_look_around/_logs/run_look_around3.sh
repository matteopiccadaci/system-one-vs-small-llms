#!/bin/bash
# Vecchio benchmark (condizioni di bench_matrix.sh) per i modelli mancanti, ZED accesa. Un batch per modello.
source ~/MCP/ollama-mcp-client/deploy/rosbot_env.sh
START=~/MCP/ollama-mcp-client/deploy/rosbot_start.sh
S1=""
LLM="granite4:350m granite4:3b qwen3.5:0.8b-bf16 qwen3.5:2b-q8_0 qwen3.5:4b-q4_K_M nemotron-3-nano:4b lfm2.5-thinking:1.2b"
export SELECTION_ONLY=1 OUT_DIR=~/benchmarks_look_around2 NOTE="rename look_around"

for m in $S1 $LLM; do
  case " $S1 " in *" $m "*) kind=s1 ;; *) kind=llm ;; esac
  batch="look_around2_$(echo "$m" | tr ':.' '--')"           # un batch diverso per ogni modello
  echo "===== $(date '+%F %T') $m ($kind) batch $batch ====="
  for old in $(ollama list | awk 'NR>1{print $1}'); do ollama rm "$old"; done
  ollama pull "$m" || { echo "!! pull fallito: $m"; continue; }

  # inizializzazione del robot (= rosbot-start-S1 / rosbot-start-LLM): ZED + action server
  $START --backend $kind --no-chat || { echo "!! init robot fallita: $m"; tail -30 ~/.cache/rosbot/zed.log; continue; }

  ~/MCP/ollama-mcp-client/deploy/bench_matrix.sh sweep --queries "medium id:see_en" \
    --backend $kind --batch "$batch" --yes --no-send || echo "!! vecchio benchmark fallito: $m"
  ollama rm "$m"
done

$START --stop
echo "===== FINITO $(date '+%F %T') ====="
