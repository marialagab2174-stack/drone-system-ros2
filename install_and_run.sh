#!/bin/bash
echo "🛠️ Préparation du système Drone (Maria Lagab)..."
cd ~/ros2_ws
colcon build --symlink-install --packages-select drone_controller
source install/setup.bash
echo "🚀 Lancement du contrôleur avec télémétrie..."
ros2 run drone_controller teleop_node
