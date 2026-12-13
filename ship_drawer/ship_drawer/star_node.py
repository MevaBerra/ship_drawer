import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool, Float32
from std_srvs.srv import Trigger


class StarNode(Node):
    def __init__(self):
        super().__init__('star_node')
        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.rem_pub = self.create_publisher(
            Float32, 'star_remaining', 10)
        self.create_subscription(
            Bool, 'crescent_done', self.on_crescent_done, 10)
        self.create_service(Trigger, 'continue_star', self.on_continue)

        self.dt = 0.05
        self.v = 0.4
        self.w = 0.5
        self.side = 2.0
        self.turn = math.radians(144)

        # Asamalar: (ileri hiz, donus hizi, sure)
        self.phases = [(self.v, 0.0, 1.5 / self.v)]
        for i in range(5):
            self.phases.append((self.v, 0.0, self.side / self.v))
            self.phases.append((0.0, self.w, self.turn / self.w))
        self.total = sum(p[0] * p[2] for p in self.phases)
        self.traveled = 0.0

        self.state = 'WAIT_TRIGGER'
        self.idx = 0
        self.elapsed = 0.0
        self.timer = self.create_timer(self.dt, self.tick)
        self.get_logger().info('Yildiz node hazir, hilal bitisi bekleniyor')

    def on_crescent_done(self, msg):
        if msg.data and self.state == 'WAIT_TRIGGER':
            self.state = 'DRAWING'
            self.get_logger().info('Hilal bitti, yildiz basliyor')

    def on_continue(self, request, response):
        if self.state == 'WAIT_SERVICE':
            self.state = 'DRAWING'
            response.success = True
            response.message = 'Devam ediliyor'
        else:
            response.success = False
            response.message = 'Su an bekleme durumunda degil'
        return response

    def tick(self):
        msg = Twist()
        if self.state == 'DRAWING' and self.idx < len(self.phases):
            v, w, dur = self.phases[self.idx]
            msg.linear.x = v
            msg.angular.z = w
            self.traveled += v * self.dt
            self.elapsed += self.dt
            if self.elapsed >= dur:
                self.idx += 1
                self.elapsed = 0.0
                if self.idx >= len(self.phases):
                    self.state = 'FINISHED'
                    self.get_logger().info('Yildiz tamamlandi')
                elif self.idx > 1 and w > 0.0:
                    # kose donusu bitti: servis bekle
                    self.state = 'WAIT_SERVICE'
                    self.get_logger().info(
                        'Kosede durdu, /continue_star servisini cagir')
        if self.state != 'WAIT_TRIGGER':
            self.cmd_pub.publish(msg)
        rem = Float32()
        rem.data = max(self.total - self.traveled, 0.0)
        self.rem_pub.publish(rem)


def main(args=None):
    rclpy.init(args=args)
    node = StarNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
