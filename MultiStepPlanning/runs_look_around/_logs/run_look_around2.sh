#!/bin/bash
# Ripetizione del vecchio benchmark (condizioni di bench_matrix.sh) + MultiStep di tev1:4b, con ZED accesa.
source ~/MCP/ollama-mcp-client/deploy/rosbot_env.sh
START=~/MCP/ollama-mcp-client/deploy/rosbot_start.sh
S1="tev1:0.8b-bf16 tev1:4b-q4_K_M"
LLM="granite4:350m granite4:3b qwen3.5:0.8b-bf16 qwen3.5:2b-q8_0 qwen3.5:4b-q4_K_M nemotron-3-nano:4b lfm2.5-thinking:1.2b"
export OUT_DIR=~/benchmarks_look_around2 NOTE="rename look_around"

for m in $S1 $LLM; do
  case " $S1 " in *" $m "*) kind=s1 ;; *) kind=llm ;; esac
  echo "===== $(date '+%F %T') $m ($kind) ====="
  for old in $(ollama list | awk 'NR>1{print $1}'); do ollama rm "$old"; done
  ollama pull "$m" || { echo "!! pull fallito: $m"; continue; }

  # inizializzazione del robot (= rosbot-start-S1 / rosbot-start-LLM): ZED + action server, lasciati accesi
  $START --backend $kind --no-chat || { echo "!! init robot fallita: $m"; tail -30 ~/.cache/rosbot/zed.log; continue; }

  ~/MCP/ollama-mcp-client/deploy/bench_matrix.sh sweep --queries "medium id:see_en" \
    --backend $kind --batch look_around2 --yes --no-send || echo "!! vecchio benchmark fallito: $m"

  if [ "$m" = "tev1:4b-q4_K_M" ]; then
    cd ~/MultiStepPlanning && ~/MCP/.venv/bin/python bench_plan.py --memory-margin-mb 100 \
      --queries look_then_person battery_and_look look_backpack_left go_then_right person_then_stop \
      --out runs_look_around --note "rename look_around $m" || echo "!! multistep fallito: $m"
  fi
  ollama rm "$m"
done

$START --stop
echo "===== FINITO $(date '+%F %T') ====="
