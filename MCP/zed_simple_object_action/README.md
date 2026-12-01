# zed_simple_object_action

Minimal ROS 2 (Humble) package exposing the `/go_to_detected_object` action:

1. reads `ObjectsStamped` from the ZED (`/zed/zed_node/obj_det/objects`);
2. selects an object by label (`label` or `sublabel`, e.g. `Person`, `Backpack`);
3. converts the object position into the camera frame when needed, using the ZED pose (`/zed/zed_node/pose`);
4. drives the robot with a P controller publishing `geometry_msgs/Twist` on `/cmd_vel`, recomputing the target on every frame.

It uses neither Nav2 nor TF.

## Frame of the object positions

Depending on the wrapper version, object positions are published either in the **camera frame**
(observed on this robot: `header.frame_id: zed_left_camera_frame`, x forward, y left) or in the **world
frame** (`map`, origin at the initial pose). The controller needs positions relative to the camera, so the
server compares the frame of the objects message with the frame of the pose message:

- if they are the same (world frame), the object is converted with the camera pose:

  ```text
  p_camera = R(q_camera)^T · (p_object - t_camera)
  ```

- otherwise the position is used as it is (already relative to the camera).

In the world-frame case the ZED positional tracking must be running, which it is anyway because object
tracking needs it. In `common_stereo.yaml` use `pos_tracking_mode: 'GEN_2'`: with GEN_3 no objects are detected.

## Notes on object identification

`Object.msg` does not expose a persistent ID. The goal therefore uses:

- `label`: label filter, compared with `label` and `sublabel` ignoring case and spaces (e.g. `Bag` accepts any bag, `Backpack` only backpacks);
- `target_index`: index in the `objects` array of the latest frame (`-1` to ignore it);
- `pick_nearest`: among the candidates, pick the nearest one.

Only objects with `tracking_available=true`, `tracking_state=1` (OK) and `confidence >= min_detection_confidence` are considered.

## Build

```bash
cd ~/ros2_ws
colcon build --packages-select zed_simple_object_action --symlink-install
source install/setup.bash
```

The same workspace must also be sourced by **rosbridge**. Otherwise rosbridge cannot import `zed_simple_object_action/action/GoToDetectedObject` and the goals sent by the MCP server fail.

The scripts in `scripts/` must be executable (`chmod +x scripts/*.py`), or `ros2 run` answers `No executable found`.

## Starting the server

```bash
ros2 run zed_simple_object_action go_to_detected_object_server.py --ros-args \
  -p objects_topic:=/zed/zed_node/obj_det/objects \
  -p pose_topic:=/zed/zed_node/pose \
  -p cmd_vel_topic:=/cmd_vel
```

## Sending a goal from the CLI

```bash
# Nearest person, stop at 0.8 m
ros2 action send_goal /go_to_detected_object \
  zed_simple_object_action/action/GoToDetectedObject \
  "{label: 'Person', target_index: -1, pick_nearest: true, stop_distance: 0.8, timeout_sec: 60.0}" --feedback

# Cancel all goals (this is what the MCP tool stop_robot does)
ros2 service call /go_to_detected_object/_action/cancel_goal action_msgs/srv/CancelGoal "{}"
```

Python test client:

```bash
ros2 run zed_simple_object_action go_to_detected_object_client.py Person -1 true 0.8 60.0
```

## Parameters

| Parameter | Default | Description |
| --- | --- | --- |
| `objects_topic` | `/zed/zed_node/obj_det/objects` | ZED objects topic |
| `pose_topic` | `/zed/zed_node/pose` | camera pose in the world frame |
| `cmd_vel_topic` | `/cmd_vel` | velocity commands (`Twist`) |
| `control_frame` | `''` | informational only: `frame_id` of the `frozen_target` in the result |
| `control_rate_hz` | `10.0` | control loop frequency |
| `linear_kp`, `angular_kp` | `0.5`, `1.6` | P gains |
| `max_linear_speed`, `max_angular_speed` | `0.20`, `0.80` | saturations (m/s, rad/s) |
| `angle_gate_for_forward_rad` | `0.35` | move forward only if the angular error is below this threshold |
| `distance_tolerance` | `0.05` | tolerance on the final distance |
| `default_stop_distance` | `0.80` | used if the goal has `stop_distance <= 0` |
| `default_timeout_sec` | `60.0` | used if the goal has `timeout_sec <= 0` |
| `min_detection_confidence` | `20.0` | minimum confidence (0–100) |
| `angular_sign` | `1.0` | set `-1.0` if the robot turns the wrong way |
| `search_spin_speed` | `0.0` | rotation (rad/s) while looking for the target (0 = stay still) |
| `lost_target_grace_sec` | `1.0` | time before switching from `waiting_target` to `searching_target` |

## Behavior

- accepts a single goal at a time (others are rejected);
- the distance is measured from the camera, not from the robot center;
- on cancel, timeout or shutdown it publishes a zero `Twist`;
- the feedback reports `phase` (`acquiring_target`, `searching_target`, `waiting_target`, `driving`), distance and angular error.
