#!/usr/bin/env python3
import math
import threading
import time
from typing import Optional

import rclpy
from geometry_msgs.msg import PointStamped, PoseStamped, Twist
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from zed_simple_object_action.action import GoToDetectedObject

try:
    from zed_msgs.msg import ObjectsStamped
except ImportError:
    from zed_interfaces.msg import ObjectsStamped


TRACKING_OK = 1


def _rotate_inverse(qx, qy, qz, qw, vx, vy, vz):
    """Rotate vector v by the inverse of the unit quaternion q (world -> body)."""
    # Rotation matrix of q, transposed.
    r00 = 1 - 2 * (qy * qy + qz * qz)
    r01 = 2 * (qx * qy - qz * qw)
    r02 = 2 * (qx * qz + qy * qw)
    r10 = 2 * (qx * qy + qz * qw)
    r11 = 1 - 2 * (qx * qx + qz * qz)
    r12 = 2 * (qy * qz - qx * qw)
    r20 = 2 * (qx * qz - qy * qw)
    r21 = 2 * (qy * qz + qx * qw)
    r22 = 1 - 2 * (qx * qx + qy * qy)
    return (
        r00 * vx + r10 * vy + r20 * vz,
        r01 * vx + r11 * vy + r21 * vz,
        r02 * vx + r12 * vy + r22 * vz,
    )


class GoToDetectedObjectServer(Node):
    def __init__(self) -> None:
        super().__init__('go_to_detected_object_server')

        self.declare_parameter('objects_topic', '/zed/zed_node/obj_det/objects')
        self.declare_parameter('pose_topic', '/zed/zed_node/pose')
        self.declare_parameter('cmd_vel_topic', '/cmd_vel')
        self.declare_parameter('control_frame', '')
        self.declare_parameter('control_rate_hz', 10.0)
        self.declare_parameter('linear_kp', 0.5)
        self.declare_parameter('angular_kp', 1.6)
        self.declare_parameter('max_linear_speed', 0.20)
        self.declare_parameter('max_angular_speed', 0.80)
        self.declare_parameter('angle_gate_for_forward_rad', 0.35)
        self.declare_parameter('distance_tolerance', 0.05)
        self.declare_parameter('default_stop_distance', 0.80)
        self.declare_parameter('default_timeout_sec', 60.0)
        self.declare_parameter('min_detection_confidence', 20.0)
        self.declare_parameter('angular_sign', 1.0)
        self.declare_parameter('search_spin_speed', 0.0)
        self.declare_parameter('lost_target_grace_sec', 1.0)

        self.objects_topic = self.get_parameter('objects_topic').value
        self.pose_topic = self.get_parameter('pose_topic').value
        self.cmd_vel_topic = self.get_parameter('cmd_vel_topic').value
        self.control_frame = self.get_parameter('control_frame').value
        self.control_rate_hz = float(self.get_parameter('control_rate_hz').value)
        self.linear_kp = float(self.get_parameter('linear_kp').value)
        self.angular_kp = float(self.get_parameter('angular_kp').value)
        self.max_linear_speed = float(self.get_parameter('max_linear_speed').value)
        self.max_angular_speed = float(self.get_parameter('max_angular_speed').value)
        self.angle_gate = float(self.get_parameter('angle_gate_for_forward_rad').value)
        self.distance_tolerance = float(self.get_parameter('distance_tolerance').value)
        self.default_stop_distance = float(self.get_parameter('default_stop_distance').value)
        self.default_timeout_sec = float(self.get_parameter('default_timeout_sec').value)
        self.min_detection_confidence = float(self.get_parameter('min_detection_confidence').value)
        self.angular_sign = float(self.get_parameter('angular_sign').value)
        self.search_spin_speed = float(self.get_parameter('search_spin_speed').value)
        self.lost_target_grace_sec = float(self.get_parameter('lost_target_grace_sec').value)

        self._data_lock = threading.Lock()
        self._busy_lock = threading.Lock()
        self._last_objects_msg: Optional[ObjectsStamped] = None
        self._last_pose_msg: Optional[PoseStamped] = None
        self._busy = False

        self._cb_group = ReentrantCallbackGroup()

        self._cmd_pub = self.create_publisher(Twist, self.cmd_vel_topic, 10)
        self._objects_sub = self.create_subscription(
            ObjectsStamped,
            self.objects_topic,
            self._objects_callback,
            10,
            callback_group=self._cb_group,
        )

        self._pose_sub = self.create_subscription(
            PoseStamped,
            self.pose_topic,
            self._pose_callback,
            10,
            callback_group=self._cb_group,
        )

        self._action_server = ActionServer(
            self,
            GoToDetectedObject,
            'go_to_detected_object',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
            callback_group=self._cb_group,
        )

        self.get_logger().info(
            f'Action ready on /go_to_detected_object | objects_topic={self.objects_topic} '
            f'pose_topic={self.pose_topic} '
            f'cmd_vel_topic={self.cmd_vel_topic} '
            f'control_frame={(self.control_frame if self.control_frame else "<message header frame>")}'
        )

    def _objects_callback(self, msg: ObjectsStamped) -> None:
        with self._data_lock:
            self._last_objects_msg = msg

    def _pose_callback(self, msg: PoseStamped) -> None:
        with self._data_lock:
            self._last_pose_msg = msg

    def goal_callback(self, goal_request: GoToDetectedObject.Goal) -> GoalResponse:
        with self._busy_lock:
            if self._busy:
                self.get_logger().warn('Goal rejected: another goal is already running.')
                return GoalResponse.REJECT
            self._busy = True

        self.get_logger().info(
            'Goal accepted request: '
            f'label="{goal_request.label}", '
            f'target_index={goal_request.target_index}, '
            f'pick_nearest={goal_request.pick_nearest}'
        )
        return GoalResponse.ACCEPT

    def cancel_callback(self, _goal_handle) -> CancelResponse:
        self.get_logger().info('Cancel requested.')
        return CancelResponse.ACCEPT

    def destroy_node(self):
        self._publish_zero()
        self._action_server.destroy()
        super().destroy_node()

    @staticmethod
    def _clamp(value: float, limit: float) -> float:
        return max(-limit, min(limit, value))

    def _publish_zero(self) -> None:
        self._cmd_pub.publish(Twist())

    def _get_latest_objects(self) -> Optional[ObjectsStamped]:
        with self._data_lock:
            return self._last_objects_msg

    def _get_latest_pose(self) -> Optional[PoseStamped]:
        with self._data_lock:
            return self._last_pose_msg

    def _is_valid_object(self, obj) -> bool:
        if obj.confidence < self.min_detection_confidence:
            return False
        if not obj.tracking_available:
            return False
        if obj.tracking_state != TRACKING_OK:
            return False
        if len(obj.position) < 2:
            return False
        x = float(obj.position[0])
        y = float(obj.position[1])
        if not math.isfinite(x) or not math.isfinite(y):
            return False
        return True

    @staticmethod
    def _norm(text: str) -> str:
        return ''.join(ch for ch in text.lower() if ch.isalnum())

    def _matches_label(self, obj, label: str) -> bool:
        """Case/space-insensitive match on label (e.g. 'Bag') or sublabel (e.g. 'Backpack')."""
        if not label:
            return True
        label = self._norm(label)
        return self._norm(obj.label) == label or self._norm(obj.sublabel) == label

    def _select_object(self, msg: ObjectsStamped, goal: GoToDetectedObject.Goal):
        if not msg.objects:
            return None

        if goal.target_index >= 0:
            idx = int(goal.target_index)
            if idx >= len(msg.objects):
                return None
            obj = msg.objects[idx]
            if not self._is_valid_object(obj):
                return None
            if goal.label and not self._matches_label(obj, goal.label):
                return None
            return idx, obj

        candidates = []
        for idx, obj in enumerate(msg.objects):
            if not self._is_valid_object(obj):
                continue
            if not self._matches_label(obj, goal.label):
                continue
            point = self._relative_point(msg, obj)
            if point is None:
                continue
            distance = math.hypot(point.point.x, point.point.y)
            candidates.append((idx, obj, distance))

        if not candidates:
            return None

        if goal.pick_nearest:
            idx, obj, _ = min(candidates, key=lambda item: item[2])
        else:
            idx, obj, _ = candidates[0]
        return idx, obj

    def _relative_point(self, msg: ObjectsStamped, obj) -> Optional[PointStamped]:
        """Object position relative to the camera (x forward, y left).

        The ZED wrapper publishes object positions in its world frame (map), so they are
        brought into the camera frame with the current camera pose. If the objects are
        already expressed in another frame (e.g. the camera frame) they are used as-is.
        """
        x = float(obj.position[0])
        y = float(obj.position[1])
        z = float(obj.position[2]) if len(obj.position) > 2 else 0.0

        point = PointStamped()
        point.header.stamp = msg.header.stamp
        point.header.frame_id = self.control_frame or msg.header.frame_id

        pose = self._get_latest_pose()
        world_frame = msg.header.frame_id
        if pose is not None and pose.header.frame_id == world_frame:
            p = pose.pose.position
            q = pose.pose.orientation
            x, y, z = _rotate_inverse(q.x, q.y, q.z, q.w, x - p.x, y - p.y, z - p.z)
            point.header.frame_id = self.control_frame or 'zed_camera_center'
        elif pose is None and world_frame in ('map', 'odom', 'world'):
            self.get_logger().warn(
                f'Objects are in "{world_frame}" but no pose received on {self.pose_topic}: '
                'positional tracking must be enabled.',
                throttle_duration_sec=5.0,
            )
            return None

        point.point.x = x
        point.point.y = y
        point.point.z = z
        return point

    def execute_callback(self, goal_handle):
        result = GoToDetectedObject.Result()
        feedback = GoToDetectedObject.Feedback()

        goal = goal_handle.request
        stop_distance = goal.stop_distance if goal.stop_distance > 0.0 else self.default_stop_distance
        timeout_sec = goal.timeout_sec if goal.timeout_sec > 0.0 else self.default_timeout_sec
        start_time = time.monotonic()
        last_seen_time = None
        selected_label = ''
        selected_index = -1
        last_point: Optional[PointStamped] = None

        try:
            feedback.phase = 'acquiring_target'
            feedback.distance = float('nan')
            feedback.heading_error = float('nan')
            feedback.selected_label = ''
            feedback.selected_index = -1
            goal_handle.publish_feedback(feedback)

            while rclpy.ok():
                if goal_handle.is_cancel_requested:
                    self._publish_zero()
                    result.success = False
                    result.message = 'Goal canceled.'
                    result.final_distance = float('nan')
                    if last_point is not None:
                        result.frozen_target = last_point
                    goal_handle.canceled()
                    return result

                elapsed = time.monotonic() - start_time
                if elapsed > timeout_sec:
                    self._publish_zero()
                    result.success = False
                    result.message = 'Timeout reached before arriving at target.'
                    result.final_distance = float('nan')
                    if last_point is not None:
                        result.frozen_target = last_point
                    goal_handle.abort()
                    return result

                msg = self._get_latest_objects()
                selection = self._select_object(msg, goal) if msg is not None else None

                if selection is None:
                    cmd = Twist()
                    if last_seen_time is None or (time.monotonic() - last_seen_time) > self.lost_target_grace_sec:
                        cmd.angular.z = self._clamp(self.search_spin_speed, self.max_angular_speed)
                        phase = 'searching_target'
                    else:
                        phase = 'waiting_target'
                    self._cmd_pub.publish(cmd)

                    feedback.phase = phase
                    feedback.distance = float('nan')
                    feedback.heading_error = float('nan')
                    feedback.selected_label = selected_label
                    feedback.selected_index = int(selected_index)
                    goal_handle.publish_feedback(feedback)

                    time.sleep(max(0.01, 1.0 / self.control_rate_hz))
                    continue

                selected_index, selected_obj = selection
                selected_label = selected_obj.label
                point = self._relative_point(msg, selected_obj)
                if point is None:
                    self._publish_zero()
                    time.sleep(max(0.01, 1.0 / self.control_rate_hz))
                    continue
                last_point = point
                last_seen_time = time.monotonic()

                x = float(point.point.x)
                y = float(point.point.y)
                distance = math.hypot(x, y)
                heading_error = math.atan2(y, x)

                feedback.phase = 'driving'
                feedback.distance = float(distance)
                feedback.heading_error = float(heading_error)
                feedback.selected_label = selected_label
                feedback.selected_index = int(selected_index)
                goal_handle.publish_feedback(feedback)

                if distance <= (stop_distance + self.distance_tolerance):
                    self._publish_zero()
                    result.success = True
                    result.message = 'Target reached.'
                    result.final_distance = float(distance)
                    result.frozen_target = point
                    goal_handle.succeed()
                    return result

                cmd = Twist()
                cmd.angular.z = self._clamp(
                    self.angular_sign * self.angular_kp * heading_error,
                    self.max_angular_speed,
                )

                if x > 0.0 and abs(heading_error) < self.angle_gate:
                    linear_cmd = self.linear_kp * max(0.0, distance - stop_distance)
                    cmd.linear.x = self._clamp(linear_cmd, self.max_linear_speed)
                else:
                    cmd.linear.x = 0.0

                self._cmd_pub.publish(cmd)
                time.sleep(max(0.01, 1.0 / self.control_rate_hz))

            self._publish_zero()
            result.success = False
            result.message = 'ROS shutdown while executing goal.'
            result.final_distance = float('nan')
            if last_point is not None:
                result.frozen_target = last_point
            goal_handle.abort()
            return result

        finally:
            self._publish_zero()
            with self._busy_lock:
                self._busy = False


def main(args=None) -> None:
    rclpy.init(args=args)
    node = GoToDetectedObjectServer()
    # One thread is busy in execute_callback: keep others free for subscriptions and cancel.
    executor = MultiThreadedExecutor(num_threads=4)
    executor.add_node(node)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
