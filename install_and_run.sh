#!/bin/bash
echo "🛠️ Préparation du système Drone..."
cd ~/ros2_ws
colcon build --symlink-install --packages-select drone_controller drone_interfaces
source install/setup.bash
echo "🚀 Lancement du contrôleur..."
ros2 run drone_controller teleop_node
