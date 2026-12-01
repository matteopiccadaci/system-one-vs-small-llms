#!/bin/bash
# Benchmark look_around: avvia ZED + action server, poi vecchio benchmark + MultiStep, un modello alla volta.
OLD_OPTS=""                     # per accorciare: OLD_OPTS="-n 20 --delay 1"
S1="tev1:0.8b-bf16 tev1:4b-q4_K_M"
LLM="granite4:350m granite4:3b qwen3.5:0.8b-bf16 qwen3.5:2b-q8_0 qwen3.5:4b-q4_K_M nemotron-3-nano:4b lfm2.5-thinking:1.2b"
TOPIC=/zed/zed_node/obj_det/objects

source ~/MCP/ollama-mcp-client/deploy/rosbot_env.sh     # ROS 2 (nohup non legge .bashrc)

echo "===== $(date '+%F %T') avvio ZED ====="
~/MCP/ollama-mcp-client/deploy/rosbot_start.sh --backend s1 --no-chat --skip-checks \
  || { echo "!! avvio ZED fallito, vedi ~/.cache/rosbot/zed.log"; exit 1; }
for i in $(seq 1 24); do                               # fino a 4 minuti
  ros2 topic list 2>/dev/null | grep -qx "$TOPIC" && break
  sleep 10
done
ros2 topic list 2>/dev/null | grep -qx "$TOPIC" \
  || { echo "!! $TOPIC non esiste: mi fermo"; tail -30 ~/.cache/rosbot/zed.log; exit 1; }
echo "ZED pronta: $TOPIC"

for m in $S1 $LLM; do
  case " $S1 " in *" $m "*) kind=s1 ;; *) kind=llm ;; esac
  echo "===== $(date '+%F %T') $m ($kind) ====="
  for old in $(ollama list | awk 'NR>1{print $1}'); do ollama rm "$old"; done
  ollama pull "$m" || { echo "!! pull fallito: $m"; continue; }

  ~/MCP/.venv/bin/rosbot-bench-$kind --queries medium see_en see_it $OLD_OPTS \
    --out ~/benchmarks_look_around --note "rename look_around $m" \
    || echo "!! vecchio benchmark fallito: $m"

  cd ~/MultiStepPlanning && ~/MCP/.venv/bin/python bench_plan.py \
    --queries look_then_person battery_and_look look_backpack_left go_then_right person_then_stop \
    --out runs_look_around --note "rename look_around $m" \
    || echo "!! multistep fallito: $m"

  ollama rm "$m"
done

~/MCP/ollama-mcp-client/deploy/rosbot_start.sh --stop
echo "===== FINITO $(date '+%F %T') ====="
