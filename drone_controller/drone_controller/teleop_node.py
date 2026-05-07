import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float32

class DroneExpert(Node):
    def __init__(self):
        super().__init__('drone_expert_node')
        self.pub_cmd = self.create_publisher(Twist, 'cmd_vel', 10)
        self.pub_batt = self.create_publisher(Float32, 'drone/battery', 10)
        self.pub_alt = self.create_publisher(Float32, 'drone/altitude', 10)
        
        self.timer = self.create_timer(1.0, self.update_telemetry)
        self.altitude = 0.0
        self.battery = 100.0
        self.get_logger().info('💎 Système Expert Drone initialisé - Prêt pour mission')

    def update_telemetry(self):
        self.battery -= 0.05
        self.pub_batt.publish(Float32(data=self.battery))
        self.pub_alt.publish(Float32(data=self.altitude))

    def move(self, z_speed):
        msg = Twist()
        msg.linear.z = z_speed
        self.altitude += z_speed
        self.pub_cmd.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = DroneExpert()
    print("\n--- 🎮 DASHBOARD DRONE ---")
    print("Commandes: T (Décollage), L (Atterrissage), S (Stop), Q (Quitter)")
    try:
        while rclpy.ok():
            cmd = input("Maria@Drone >> ").upper()
            if cmd == 'T': node.move(1.0); print("⬆️  Montée...")
            elif cmd == 'L': node.move(-1.0); print("⬇️  Descente...")
            elif cmd == 'S': node.move(0.0); print("🛑 Stationnaire")
            elif cmd == 'Q': break
    except KeyboardInterrupt: pass
    node.destroy_node()
    rclpy.shutdown()
