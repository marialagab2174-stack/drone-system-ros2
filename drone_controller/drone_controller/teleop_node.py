import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys

class DroneCommander(Node):
    def __init__(self):
        super().__init__('drone_commander')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.get_logger().info('🛸 Système de commande Drone activé (Maria Lagab)')
        print("\n--- Commandes du Drone ---")
        print("T: Décollage (Takeoff)")
        print("L: Atterrissage (Land)")
        print("S: Arrêt d'urgence (Stop)")
        print("Q: Quitter")
        print("--------------------------\n")

    def send_cmd(self, z_speed):
        msg = Twist()
        msg.linear.z = float(z_speed)
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DroneCommander()
    
    try:
        while rclpy.ok():
            key = input("Entrez une commande : ").upper()
            if key == 'T':
                node.send_cmd(1.0)
                node.get_logger().info('⬆️ Décollage !')
            elif key == 'L':
                node.send_cmd(-1.0)
                node.get_logger().info('⬇️ Atterrissage...')
            elif key == 'S':
                node.send_cmd(0.0)
                node.get_logger().info('🛑 Arrêt d\'urgence / Vol stationnaire')
            elif key == 'Q':
                break
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
