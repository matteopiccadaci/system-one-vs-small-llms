"""Tools that run nothing: the planning benchmark asks whether a model can *plan*, not whether the robot moves.

`MockTools` answers every call at once with a plausible result, so that

* an LLM, which gets the result of each call back in the conversation, sees what the real tool would have said
  (a battery level, the objects in view, "goal dispatched"), and has no reason to call it again;
* System One, whose argument questions list topics, nodes, services and actions of the robot, finds some.

The results are fixed, so every model is shown the same thing. No robot, ZED or ROS is involved.
"""

from __future__ import annotations

from typing import Any

from zed_labels import resolve_zed_label

TOPICS = [
    "/cmd_vel",
    "/odom",
    "/scan",
    "/battery_state",
    "/tf",
    "/zed/zed_node/obj_det/objects",
    "/zed/zed_node/left/image_rect_color",
]
TOPIC_TYPES = [
    "geometry_msgs/msg/Twist",
    "nav_msgs/msg/Odometry",
    "sensor_msgs/msg/LaserScan",
    "sensor_msgs/msg/BatteryState",
    "tf2_msgs/msg/TFMessage",
    "zed_msgs/msg/ObjectsStamped",
    "sensor_msgs/msg/Image",
]
NODES = ["/rosbot", "/rosbridge_websocket", "/zed/zed_node", "/go_to_detected_object_server"]
SERVICES = ["/rosbot/get_parameters", "/zed/zed_node/reset_odometry", "/zed/zed_node/set_pose"]
ACTIONS = ["/go_to_detected_object"]


def canned_result(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """What the tool `name` would plausibly answer to this call."""
    if name == "get_topics":
        return {"topics": list(TOPICS), "types": list(TOPIC_TYPES), "topic_count": len(TOPICS)}
    if name == "get_nodes":
        return {"nodes": list(NODES), "node_count": len(NODES)}
    if name == "get_services":
        return {"services": list(SERVICES), "service_count": len(SERVICES)}
    if name == "get_actions":
        return {"actions": list(ACTIONS), "action_count": len(ACTIONS)}
    if name == "get_battery_state":
        return {"percentage": 76.0, "voltage": 12.1}
    if name == "get_zed_object_labels":
        return {
            "objects": [
                {"label": "Backpack", "sublabel": "backpack", "confidence": 92.0, "distance": 2.4},
                {"label": "Person", "sublabel": "person", "confidence": 88.0, "distance": 3.1},
            ],
            "count": 2,
        }
    if name == "go_to_detected_object":
        target = str(arguments.get("target_object") or "")
        return {
            "success": True,
            "label": resolve_zed_label(target) if target else "",
            "goal_id": "goal-1",
            "finished": False,
            "note": "Goal dispatched. Use stop_robot() to interrupt it.",
        }
    if name == "move_robot":
        return {"direction": arguments.get("direction", ""), "duration": arguments.get("duration", 1.0)}
    if name == "stop_robot":
        return {"cancel": {"goals_canceling": 1}}
    if name == "detect_ros_version":
        return {"ros_version": "2", "distro": "humble"}
    return {"success": True}


class MockTools:
    """A `ToolCaller` that answers with `canned_result` and remembers what it was asked."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, dict[str, Any]]] = []

    async def call_tool(self, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        self.calls.append((name, dict(arguments)))
        return canned_result(name, arguments)
