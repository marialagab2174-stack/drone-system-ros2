import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class DroneTakeoffNode(Node):
    def __init__(self):
        super().__init__('drone_takeoff_node')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.get_logger().info('🚀 Nœud de décollage initialisé pour Maria !')
        self.timer = self.create_timer(2.0, self.takeoff)
        self.has_taken_off = False

    def takeoff(self):
        if not self.has_taken_off:
            msg = Twist()
            msg.linear.z = 1.0  
            self.publisher_.publish(msg)
            self.get_logger().info('⬆️ Décollage en cours...')
            time.sleep(3.0)
            msg.linear.z = 0.0
            self.publisher_.publish(msg)
            self.get_logger().info('⚓ Altitude stabilisée.')
            self.has_taken_off = True

def main(args=None):
    rclpy.init(args=args)
    node = DroneTakeoffNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
