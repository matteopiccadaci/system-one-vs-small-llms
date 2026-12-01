"""ROSbot XL tools for ROS MCP: ZED object detection, object following and basic motion.

These tools take only simple, fully-specified arguments so that they can be driven by
System One models, which choose among options but do not generate free-form text.
Topic names can be overridden with environment variables (see _env below).
"""

import math
import os
import re
import time
import unicodedata
from collections.abc import Callable

from fastmcp import FastMCP
from mcp.types import ToolAnnotations

from ros_mcp.tools.actions import _build_action_import_troubleshooting, _generate_goal_id
from ros_mcp.utils.websocket import WebSocketManager, parse_input


def _env(name: str, default: str) -> str:
    return os.getenv(name, default).strip() or default


ZED_OBJECTS_TOPIC = _env("ZED_OBJECTS_TOPIC", "/zed/zed_node/obj_det/objects")
GO_TO_ACTION_NAME = _env("GO_TO_ACTION_NAME", "/go_to_detected_object")
GO_TO_ACTION_TYPE = "zed_simple_object_action/action/GoToDetectedObject"
CMD_VEL_TOPIC = _env("ROSBOT_CMD_VEL_TOPIC", "/cmd_vel")
CMD_VEL_TYPE = _env("ROSBOT_CMD_VEL_TYPE", "geometry_msgs/msg/Twist")
BATTERY_TOPIC = _env("ROSBOT_BATTERY_TOPIC", "/battery_state")

# Safety limits for move_robot.
MAX_LINEAR_SPEED = 0.3  # m/s
MAX_ANGULAR_SPEED = 1.0  # rad/s
MAX_MOVE_DURATION = 5.0  # s
PUBLISH_RATE_HZ = 10.0

# English words mapped to ZED object detection labels/sublabels (MULTI_CLASS model).
# The action server matches the goal label case-insensitively against label OR sublabel.
ZED_LABEL_ALIASES = {
    "Person": {"person", "people", "human"},
    "Bag": {"bag", "bags"},
    "Backpack": {"backpack"},
    "Handbag": {"handbag"},
    "Suitcase": {"suitcase", "trolley"},
    "Vehicle": {"vehicle"},
    "Bicycle": {"bicycle", "bike"},
    "Car": {"car", "automobile"},
    "Motorbike": {"motorbike"},
    "Animal": {"animal"},
    "Dog": {"dog"},
    "Cat": {"cat"},
    "Electronics": {"electronics"},
    "Laptop": {"laptop", "computer", "pc"},
    "Cellphone": {"cellphone", "phone", "smartphone"},
    "Fruit/Vegetable": {"fruit", "vegetable"},
    "Apple": {"apple"},
    "Banana": {"banana"},
    "Orange": {"orange"},
    "Carrot": {"carrot"},
    "Sport": {"sport"},
    "Sportsball": {"ball", "sportsball"},
}
_ALIAS_TO_LABEL = {
    alias: label for label, aliases in ZED_LABEL_ALIASES.items() for alias in aliases
}


def _normalize_text(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value or "")
    without_marks = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9/]+", " ", without_marks.lower()).strip()


def resolve_zed_label(text: str) -> str:
    """Map a word or a short phrase to a ZED label, e.g. 'go to the backpack' -> 'Backpack'.

    Returns an empty string if no known object is mentioned.
    """
    normalized = _normalize_text(text)
    if not normalized:
        return ""
    for label in ZED_LABEL_ALIASES:
        if normalized == label.lower():
            return label
    # Last mentioned object wins ("go to the person with the backpack" is ambiguous anyway).
    matches = [_ALIAS_TO_LABEL[tok] for tok in normalized.split() if tok in _ALIAS_TO_LABEL]
    return matches[-1] if matches else ""


def _to_finite_float(value) -> float | None:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if math.isfinite(parsed) else None


def _subscribe_once(
    ws_manager: WebSocketManager,
    topic: str,
    timeout: float,
    msg_type: str = "",
    accept: Callable[[dict], bool] | None = None,
    grace: float = 0.0,
) -> dict:
    """Return {"msg": <message dict>, "msg_type": ...} for a message on topic, or {"error": ...}.

    Without `accept` the first message is returned. With `accept`, messages are read until one
    satisfies it; if none does within `grace` seconds after the first message, the last message
    received is returned (e.g. the ZED publishes an empty object list now and then, so a single
    sample can wrongly say "nothing detected").
    """
    with ws_manager:
        if not msg_type:
            type_response = ws_manager.request(
                {
                    "op": "call_service",
                    "service": "/rosapi/topic_type",
                    "type": "rosapi/TopicType",
                    "args": {"topic": topic},
                    "id": f"rosbot_topic_type_{topic.replace('/', '_')}",
                },
                timeout=timeout,
            )
            if "error" in type_response:
                return {"error": f"Failed to resolve type of {topic}: {type_response['error']}"}
            if type_response.get("result") is False:
                msg = type_response.get("values", {}).get("message", "service call failed")
                return {"error": f"Failed to resolve type of {topic}: {msg}"}
            msg_type = type_response.get("values", {}).get("type", "")
            if not msg_type:
                return {"error": f"Topic {topic} does not exist (is the publisher running?)"}

        send_error = ws_manager.send(
            {"op": "subscribe", "topic": topic, "type": msg_type, "queue_length": 1}
        )
        if send_error:
            return {"error": f"Failed to subscribe to {topic}: {send_error}"}

        try:
            end_time = time.time() + timeout
            last_msg = None
            settle_until = None
            while time.time() < end_time:
                if settle_until is not None and time.time() >= settle_until:
                    break
                raw = ws_manager.receive(timeout=max(0.1, min(0.5, end_time - time.time())))
                if raw is None:
                    continue
                data, _ = parse_input(raw, expects_image=False)
                if not isinstance(data, dict):
                    continue
                if data.get("op") == "status" and data.get("level") == "error":
                    return {"error": f"Rosbridge error: {data.get('msg', 'unknown error')}"}
                if data.get("op") == "publish" and data.get("topic") == topic:
                    msg = data.get("msg")
                    if not isinstance(msg, dict):
                        return {"error": f"Invalid message received on {topic}"}
                    if accept is None or accept(msg):
                        return {"msg": msg, "msg_type": msg_type}
                    last_msg = msg
                    if settle_until is None:
                        settle_until = min(end_time, time.time() + grace)
            if last_msg is not None:
                return {"msg": last_msg, "msg_type": msg_type}
            return {"error": f"No message received on {topic} within {timeout:.0f} s"}
        finally:
            ws_manager.send({"op": "unsubscribe", "topic": topic})


def _drain(ws: WebSocketManager) -> None:
    """Discard pending messages (e.g. results of previous goals) on an open connection."""
    if ws.ws is None:
        return
    while ws.receive(timeout=0.05) is not None:
        pass


def _twist(linear_x: float = 0.0, angular_z: float = 0.0) -> dict:
    msg = {
        "linear": {"x": float(linear_x), "y": 0.0, "z": 0.0},
        "angular": {"x": 0.0, "y": 0.0, "z": float(angular_z)},
    }
    if CMD_VEL_TYPE.endswith("TwistStamped"):
        return {"header": {"frame_id": "base_link"}, "twist": msg}
    return msg


def register_rosbot_tools(mcp: FastMCP, ws_manager: WebSocketManager) -> None:
    """Register ROSbot XL / ZED specific tools."""
    goal_ws = WebSocketManager(ws_manager.ip, ws_manager.port, ws_manager.default_timeout)

    @mcp.tool(
        description=(
            "List the objects currently detected by the ZED camera (label, sublabel, confidence "
            "and distance in meters).\nExample:\nget_zed_object_labels()"
        ),
        annotations=ToolAnnotations(title="Get ZED Object Labels", readOnlyHint=True),
    )
    def get_zed_object_labels(timeout: float = 5.0, observe: float = 2.0) -> dict:
        """
        Read the ZED object detection topic and list the detected objects.

        Args:
            timeout (float): Seconds to wait for the first message. Default = 5.0.
            observe (float): Seconds to keep listening when the first messages have no objects,
                because the ZED sometimes publishes empty lists between detections. Default = 2.0.

        Returns:
            dict: {"objects": [{"label", "sublabel", "confidence", "distance"}, ...], "count": n}
                or {"error": "..."}.
        """
        result = _subscribe_once(
            ws_manager,
            ZED_OBJECTS_TOPIC,
            timeout,
            accept=lambda msg: bool(msg.get("objects")),
            grace=max(0.0, observe),
        )
        if "error" in result:
            return result

        objects = []
        for obj in result["msg"].get("objects", []) or []:
            if not isinstance(obj, dict):
                continue
            position = obj.get("position") or []
            distance = None
            if isinstance(position, list) and len(position) >= 2:
                x, y = _to_finite_float(position[0]), _to_finite_float(position[1])
                if x is not None and y is not None:
                    distance = round(math.hypot(x, y), 2)
            confidence = _to_finite_float(obj.get("confidence"))
            objects.append(
                {
                    "label": str(obj.get("label", "")),
                    "sublabel": str(obj.get("sublabel", "")),
                    "confidence": round(confidence, 1) if confidence is not None else None,
                    "distance": distance,
                }
            )
        objects.sort(key=lambda o: o["distance"] if o["distance"] is not None else math.inf)
        return {"objects": objects, "count": len(objects)}

    @mcp.tool(
        description=(
            "Drive the robot towards an object detected by the ZED camera (e.g. a person, a "
            "backpack, a suitcase). The goal is sent to the /go_to_detected_object action and the "
            "tool returns right after dispatch.\n"
            "Example:\ngo_to_detected_object(target_object='person')"
        ),
        annotations=ToolAnnotations(title="Go To Detected Object", destructiveHint=True),
    )
    def go_to_detected_object(
        target_object: str = "",
        stop_distance: float = 0.6,
        timeout_sec: float = 60.0,
        pick_nearest: bool = True,
    ) -> dict:
        """
        Send a goal to /go_to_detected_object (zed_simple_object_action).

        Args:
            target_object (str): Object name ('person', 'backpack', ...) or a ZED label.
                Empty string means "any detected object".
            stop_distance (float): Distance in meters at which the robot stops. Default = 0.6.
            timeout_sec (float): Timeout for acquisition + motion on the action server. Default = 60.
            pick_nearest (bool): Select the nearest matching object. Default = True.

        Returns:
            dict: {"success", "label", "goal", "goal_id"} or {"error": ...}.
        """
        if stop_distance < 0.0:
            return {"error": "stop_distance must be >= 0"}
        if timeout_sec <= 0.0:
            return {"error": "timeout_sec must be > 0"}

        label = ""
        if target_object and target_object.strip():
            label = resolve_zed_label(target_object)
            if not label:
                return {
                    "error": f"Unknown object '{target_object}'",
                    "known_labels": list(ZED_LABEL_ALIASES),
                }

        goal = {
            "label": label,
            "target_index": -1,
            "pick_nearest": bool(pick_nearest),
            "stop_distance": float(stop_distance),
            "timeout_sec": float(timeout_sec),
        }
        goal_id = _generate_goal_id()
        message = {
            "op": "send_action_goal",
            "id": goal_id,
            "action": GO_TO_ACTION_NAME,
            "action_type": GO_TO_ACTION_TYPE,
            "args": goal,
            "feedback": False,
        }

        # The goal is sent on a dedicated connection that stays open after the tool returns:
        # closing the rosbridge client that owns a goal may abort it.
        if (goal_ws.ip, goal_ws.port) != (ws_manager.ip, ws_manager.port):
            goal_ws.close()
            goal_ws.set_ip(ws_manager.ip, ws_manager.port)
        _drain(goal_ws)
        send_error = goal_ws.send(message)
        if send_error:
            return {"error": f"Failed to send goal: {send_error}", "label": label}

        # rosbridge reports import/availability problems (and rejected goals) almost immediately.
        raw = goal_ws.receive(timeout=2.0)
        data, _ = parse_input(raw, expects_image=False) if raw is not None else (None, False)
        if (
            isinstance(data, dict)
            and data.get("op") == "status"
            and str(data.get("level", "")).lower() == "error"
        ):
            error = str(data.get("msg", "unknown rosbridge error"))
            result = {"error": f"Rosbridge error: {error}", "label": label, "goal": goal}
            if "import" in error.lower() or "no module named" in error.lower():
                result["troubleshooting"] = _build_action_import_troubleshooting(GO_TO_ACTION_TYPE)
            return result
        if isinstance(data, dict) and data.get("op") == "action_result":
            values = data.get("values", {}) or {}
            return {
                "success": bool(values.get("success", False)),
                "label": label,
                "goal": goal,
                "goal_id": goal_id,
                "message": values.get("message", ""),
                "finished": True,
            }

        return {
            "success": True,
            "label": label,
            "goal": goal,
            "goal_id": goal_id,
            "finished": False,
            "note": "Goal dispatched. Use stop_robot() to interrupt it.",
        }

    @mcp.tool(
        description=(
            "Stop the robot immediately: cancel any running go_to_detected_object goal and "
            "publish a zero velocity command.\nExample:\nstop_robot()"
        ),
        annotations=ToolAnnotations(title="Stop Robot", destructiveHint=False),
    )
    def stop_robot() -> dict:
        """
        Cancel all /go_to_detected_object goals and publish a zero Twist on the cmd_vel topic.

        Returns:
            dict: {"success": bool, "cancel": ..., "cmd_vel": ...}
        """
        # A CancelGoal request with zero goal_id and zero stamp cancels all goals.
        with ws_manager:
            cancel_response = ws_manager.request(
                {
                    "op": "call_service",
                    "service": f"{GO_TO_ACTION_NAME}/_action/cancel_goal",
                    "type": "action_msgs/srv/CancelGoal",
                    "args": {},
                    "id": "rosbot_stop_cancel_goal",
                },
                timeout=3.0,
            )
        if "error" in cancel_response or cancel_response.get("result") is False:
            cancel = {"ok": False, "detail": cancel_response.get("error", "service call failed")}
        else:
            values = cancel_response.get("values", {}) or {}
            cancel = {"ok": True, "goals_canceling": len(values.get("goals_canceling", []) or [])}

        publish = _publish_twist_sequence(ws_manager, [(_twist(), 0.3)])
        return {"success": "error" not in publish, "cancel": cancel, "cmd_vel": publish}

    @mcp.tool(
        description=(
            "Move the robot for a short time in one direction: 'forward', 'backward', 'left' "
            "(rotate counter-clockwise) or 'right' (rotate clockwise). The robot stops at the end.\n"
            "Example:\nmove_robot(direction='forward', duration=1.0)"
        ),
        annotations=ToolAnnotations(title="Move Robot", destructiveHint=True),
    )
    def move_robot(
        direction: str,
        duration: float = 1.0,
        linear_speed: float = 0.15,
        angular_speed: float = 0.5,
    ) -> dict:
        """
        Publish a constant velocity command for `duration` seconds, then a zero command.

        Args:
            direction (str): 'forward', 'backward', 'left' or 'right'.
            duration (float): Seconds of motion, capped at 5 s. Default = 1.0.
            linear_speed (float): m/s for forward/backward, capped at 0.3. Default = 0.15.
            angular_speed (float): rad/s for left/right, capped at 1.0. Default = 0.5.

        Returns:
            dict: {"success": True, "direction", "duration", "published_count"} or {"error": ...}.
        """
        direction = (direction or "").strip().lower()
        duration = max(0.0, min(float(duration), MAX_MOVE_DURATION))
        v = min(abs(float(linear_speed)), MAX_LINEAR_SPEED)
        w = min(abs(float(angular_speed)), MAX_ANGULAR_SPEED)
        velocities = {
            "forward": (v, 0.0),
            "backward": (-v, 0.0),
            "left": (0.0, w),
            "right": (0.0, -w),
        }
        if direction not in velocities:
            return {"error": f"Invalid direction '{direction}'", "valid": list(velocities)}
        if duration <= 0.0:
            return {"error": "duration must be > 0"}

        linear_x, angular_z = velocities[direction]
        result = _publish_twist_sequence(
            ws_manager, [(_twist(linear_x, angular_z), duration), (_twist(), 0.0)]
        )
        if "error" in result:
            return result
        return {"success": True, "direction": direction, "duration": duration, **result}

    @mcp.tool(
        description=(
            "Read the robot battery state (voltage and charge percentage).\n"
            "Example:\nget_battery_state()"
        ),
        annotations=ToolAnnotations(title="Get Battery State", readOnlyHint=True),
    )
    def get_battery_state(timeout: float = 5.0) -> dict:
        """
        Read one sensor_msgs/BatteryState message.

        Args:
            timeout (float): Seconds to wait for a message. Default = 5.0.

        Returns:
            dict: {"voltage", "percentage", "power_supply_status"} or {"error": ...}.
        """
        result = _subscribe_once(ws_manager, BATTERY_TOPIC, timeout)
        if "error" in result:
            return result
        msg = result["msg"]
        percentage = _to_finite_float(msg.get("percentage"))
        if percentage is not None and percentage <= 1.0:
            percentage *= 100.0  # BatteryState.percentage is 0..1
        voltage = _to_finite_float(msg.get("voltage"))
        return {
            "topic": BATTERY_TOPIC,
            "voltage": round(voltage, 2) if voltage is not None else None,
            "percentage": round(percentage, 1) if percentage is not None else None,
            "power_supply_status": msg.get("power_supply_status"),
        }


def _publish_twist_sequence(ws_manager: WebSocketManager, steps: list[tuple[dict, float]]) -> dict:
    """Publish each Twist repeatedly at PUBLISH_RATE_HZ for its duration (at least once)."""
    period = 1.0 / PUBLISH_RATE_HZ
    count = 0
    with ws_manager:
        error = ws_manager.send({"op": "advertise", "topic": CMD_VEL_TOPIC, "type": CMD_VEL_TYPE})
        if error:
            return {"error": f"Failed to advertise {CMD_VEL_TOPIC}: {error}"}
        # Give DDS discovery time to match the publisher, otherwise the first messages are lost.
        time.sleep(0.3)
        try:
            for msg, duration in steps:
                end_time = time.time() + duration
                while True:
                    error = ws_manager.send({"op": "publish", "topic": CMD_VEL_TOPIC, "msg": msg})
                    if error:
                        return {"error": f"Failed to publish on {CMD_VEL_TOPIC}: {error}"}
                    count += 1
                    if time.time() + period > end_time:
                        break
                    time.sleep(period)
        finally:
            ws_manager.send({"op": "unadvertise", "topic": CMD_VEL_TOPIC})
    return {"topic": CMD_VEL_TOPIC, "published_count": count}
