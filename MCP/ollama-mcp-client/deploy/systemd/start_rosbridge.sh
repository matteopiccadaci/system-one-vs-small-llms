#!/usr/bin/env bash
# Starts rosbridge with the same ROS environment as the robot and the custom interfaces
# (zed_msgs, zed_simple_object_action) so that the MCP server can use them.
set -eo pipefail

source /opt/ros/humble/setup.bash

# Husarion snap: same DDS / ROS_DOMAIN_ID settings as the rosbot snap
if [ -f /var/snap/rosbot/common/ros.env ]; then
  source /var/snap/rosbot/common/ros.env
fi

# Workspace with zed-ros2-wrapper and zed_simple_object_action
ROS2_WS="${ROS2_WS:-$HOME/ros2_ws}"
if [ -f "$ROS2_WS/install/setup.bash" ]; then
  source "$ROS2_WS/install/setup.bash"
fi

exec ros2 launch rosbridge_server rosbridge_websocket_launch.xml
