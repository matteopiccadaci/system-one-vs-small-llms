# Environment and quick commands for the ROSbot XL. Meant to be sourced, not executed.
# Add it to ~/.bashrc (see the README):
#   [ -f "$HOME/MCP/ollama-mcp-client/deploy/rosbot_env.sh" ] && source "$HOME/MCP/ollama-mcp-client/deploy/rosbot_env.sh"
#
# Optional variables, to set before sourcing this file:
#   ROS2_WS      ROS 2 workspace            (default: ~/ros2_ws)
#   MCP_DIR      MCP folder                 (default: ~/MCP)
#   ZED_MODEL    ZED camera_model           (default: zed2)
#
# The model is not configurable: the robot has a single model installed in Ollama and the client
# uses that one (a System One model for rosbot-start-S1, an LLM for rosbot-start-LLM).

_rosbot_source() { [ -f "$1" ] && . "$1"; }

# Same order as the rosbridge service (deploy/systemd/start_rosbridge.sh).
_rosbot_source /opt/ros/humble/setup.bash
_rosbot_source /var/snap/rosbot/common/ros.env
_rosbot_source "${ROS2_WS:-$HOME/ros2_ws}/install/setup.bash"

# Do NOT add the venv to PATH: ROS scripts (#!/usr/bin/env python3) would pick up the
# Python without rclpy. The client is therefore called with its full path.

# One command for everything: ZED + action server + client (see deploy/rosbot_start.sh).
# The model installed in Ollama must match: a System One model for S1, an LLM for LLM.
rosbot-start-S1() {
  "${MCP_DIR:-$HOME/MCP}/ollama-mcp-client/deploy/rosbot_start.sh" --backend s1 "$@"
}
rosbot-start-LLM() {
  "${MCP_DIR:-$HOME/MCP}/ollama-mcp-client/deploy/rosbot_start.sh" --backend llm "$@"
}

# Benchmarks (see the README): same checks and stack as above, then the benchmark runner instead of the chat.
# Options after the name go to the runner, e.g. `rosbot-bench-S1 -n 20 --note "bag on the floor, 1.5 m"`.
rosbot-bench-S1() {
  "${MCP_DIR:-$HOME/MCP}/ollama-mcp-client/deploy/rosbot_start.sh" --backend s1 --bench "$@"
}
rosbot-bench-LLM() {
  "${MCP_DIR:-$HOME/MCP}/ollama-mcp-client/deploy/rosbot_start.sh" --backend llm --bench "$@"
}

# Terminal 1: ZED. The odom TF is already published by the rosbot snap, so the ZED must not publish it.
rosbot-zed() {
  ros2 launch zed_wrapper zed_camera.launch.py \
    camera_model:="${ZED_MODEL:-zed2}" publish_tf:=false publish_map_tf:=false "$@"
}

# Terminal 2: action server to drive towards detected objects.
rosbot-action() {
  ros2 run zed_simple_object_action go_to_detected_object_server.py "$@"
}

# Terminal 3: the chat clients, e.g. `rosbot-chat-s1 -v` or `rosbot-chat-llm -c "what do you see?"`.
rosbot-chat-s1() {
  "${MCP_DIR:-$HOME/MCP}/.venv/bin/rosbot-chat-s1" "$@"
}
rosbot-chat-llm() {
  "${MCP_DIR:-$HOME/MCP}/.venv/bin/rosbot-chat-llm" "$@"
}
