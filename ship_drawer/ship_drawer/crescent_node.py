import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool, Float32


class CrescentNode(Node):
    def __init__(self):
        super().__init__('crescent_node')
        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.done_pub = self.create_publisher(Bool, 'crescent_done', 10)
        self.rem_pub = self.create_publisher(
            Float32, 'crescent_remaining', 10)

        self.dt = 0.05
        v = 0.4
        # (ileri hiz, donus hizi, sure)
        self.segments = [
            (v, 0.4, math.radians(270) / 0.4),
            (0.0, 0.5, math.radians(105) / 0.5),
            (v, -0.49, math.radians(120) / 0.49),
        ]
        self.total = sum(s[0] * s[2] for s in self.segments)
        self.traveled = 0.0
        self.idx = 0
        self.elapsed = 0.0
        self.timer = self.create_timer(self.dt, self.tick)
        self.get_logger().info('Hilal cizimi basliyor')

    def tick(self):
        msg = Twist()
        if self.idx < len(self.segments):
            v, w, dur = self.segments[self.idx]
            msg.linear.x = v
            msg.angular.z = w
            self.traveled += v * self.dt
            self.elapsed += self.dt
            if self.elapsed >= dur:
                self.idx += 1
                self.elapsed = 0.0
        self.cmd_pub.publish(msg)

        remaining = Float32()
        remaining.data = max(self.total - self.traveled, 0.0)
        self.rem_pub.publish(remaining)

        done = Bool()
        done.data = self.idx >= len(self.segments)
        self.done_pub.publish(done)


def main(args=None):
    rclpy.init(args=args)
    node = CrescentNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
