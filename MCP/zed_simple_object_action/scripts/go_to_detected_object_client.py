#!/usr/bin/env python3
import sys

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

from zed_simple_object_action.action import GoToDetectedObject


class GoToDetectedObjectClient(Node):
    def __init__(self) -> None:
        super().__init__('go_to_detected_object_client')
        self._client = ActionClient(self, GoToDetectedObject, 'go_to_detected_object')

    def send_goal(
        self,
        label: str,
        target_index: int,
        pick_nearest: bool,
        stop_distance: float,
        timeout_sec: float,
    ) -> None:
        goal = GoToDetectedObject.Goal()
        goal.label = label
        goal.target_index = target_index
        goal.pick_nearest = pick_nearest
        goal.stop_distance = stop_distance
        goal.timeout_sec = timeout_sec

        self._client.wait_for_server()
        self.get_logger().info('Sending goal...')
        send_future = self._client.send_goal_async(goal, feedback_callback=self.feedback_callback)
        send_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future) -> None:
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected.')
            rclpy.shutdown()
            return

        self.get_logger().info('Goal accepted.')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def feedback_callback(self, feedback_msg) -> None:
        fb = feedback_msg.feedback
        self.get_logger().info(
            f'phase={fb.phase} distance={fb.distance:.3f} heading={fb.heading_error:.3f} '
            f'label={fb.selected_label} index={fb.selected_index}'
        )

    def result_callback(self, future) -> None:
        result = future.result().result
        self.get_logger().info(
            f'success={result.success} message="{result.message}" final_distance={result.final_distance:.3f}'
        )
        if result.frozen_target.header.frame_id:
            p = result.frozen_target.point
            self.get_logger().info(
                f'frozen_target({result.frozen_target.header.frame_id}) = '
                f'[{p.x:.3f}, {p.y:.3f}, {p.z:.3f}]'
            )
        rclpy.shutdown()


def main(args=None) -> None:
    rclpy.init(args=args)

    label = ''
    target_index = -1
    pick_nearest = True
    stop_distance = 0.8
    timeout_sec = 60.0

    if len(sys.argv) > 1:
        label = sys.argv[1]
    if len(sys.argv) > 2:
        target_index = int(sys.argv[2])
    if len(sys.argv) > 3:
        pick_nearest = sys.argv[3].lower() in ('1', 'true', 'yes', 'y')
    if len(sys.argv) > 4:
        stop_distance = float(sys.argv[4])
    if len(sys.argv) > 5:
        timeout_sec = float(sys.argv[5])

    node = GoToDetectedObjectClient()
    node.send_goal(label, target_index, pick_nearest, stop_distance, timeout_sec)
    rclpy.spin(node)
    node.destroy_node()


if __name__ == '__main__':
    main()
