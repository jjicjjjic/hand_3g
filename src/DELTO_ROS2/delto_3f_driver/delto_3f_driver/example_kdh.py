#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray
import time


class GripperCommander(Node):
    def __init__(self):
        super().__init__('gripper_commander')
        self.pub = self.create_publisher(Float32MultiArray, 'gripper/target_joint', 10)

    def send_target(self, angles_deg):
        msg = Float32MultiArray()
        # 그리퍼는 radian 단위이므로 deg → rad 변환
        msg.data = [a * 3.14159 / 180.0 for a in angles_deg]
        self.pub.publish(msg)
        self.get_logger().info(f'Sent joint target: {angles_deg}')


def main(args=None):
    rclpy.init(args=args)
    node = GripperCommander()

    # 예시: 모든 관절을 10도씩 닫기
    open_pose = [0.0] * 12
    close_pose = [10.0] * 12

    node.send_target(open_pose)
    time.sleep(2)

    node.send_target(close_pose)
    time.sleep(2)

    node.send_target(open_pose)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
