import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float32
import random

class DroneSuperController(Node):
    def __init__(self):
        super().__init__('drone_super_controller')
        self.pub_cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.pub_batt = self.create_publisher(Float32, 'drone/battery', 10)
        self.pub_alt = self.create_publisher(Float32, 'drone/altitude', 10)
        
        self.timer = self.create_timer(1.0, self.update_telemetry)
        self.altitude = 0.0
        self.battery = 100.0
        self.get_logger().info('💎 Système Expert Drone initialisé - Maria Lagab')

    def update_telemetry(self):
        # Simulation de décharge batterie
        self.battery -= 0.1
        self.pub_batt.publish(Float32(data=self.battery))
        # Publication altitude
        self.pub_alt.publish(Float32(data=self.altitude))

    def move(self, z_speed):
        msg = Twist()
        msg.linear.z = z_speed
        self.altitude += z_speed
        self.pub_cmd.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DroneSuperController()
    print("--- 🎮 CONTRÔLEUR EXPERT ACTIF ---")
    try:
        while rclpy.ok():
            cmd = input("Commande (T:Takeoff, L:Land, S:Stop): ").upper()
            if cmd == 'T': node.move(1.0)
            elif cmd == 'L': node.move(-1.0)
            elif cmd == 'S': node.move(0.0)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()
