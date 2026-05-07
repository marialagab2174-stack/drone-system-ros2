# 🛸 Drone Intelligence System (Full Stack ROS 2)
**Auteur : Maria Lagab** | *Spécialité : Robotique et Systèmes Intelligents*

## 🌟 Vue d'ensemble
Ce projet est un framework complet pour le contrôle, la simulation et la télémétrie d'un drone multirotor.

## 📂 Architecture du Workspace
| Package | Rôle |
| :--- | :--- |
| **drone_controller** | Logique de commande et nœuds Python. |
| **drone_interfaces** | Définitions personnalisées de Messages (Altitude, Batterie) et Services. |
| **drone_description** | Modèle géométrique (URDF) pour la visualisation RViZ. |
| **drone_bringup** | Fichiers Launch pour démarrer tout le système d'un coup. |

## 🛠️ Installation Industrielle
```bash
cd ~/ros2_ws
# Installation des dépendances
rosdep install -i --from-path src --rosdistro jazzy -y
# Build complet
colcon build --symlink-install
source install/setup.bash
```

## 🎮 Guide des Commandes de Vol
Lancer le système complet :
```bash
ros2 launch drone_bringup drone_full_system.launch.py
```

### Raccourcis Terminal
- **T** : Takeoff (Décollage automatique)
- **L** : Land (Atterrissage sécurisé)
- **S** : Emergency Stop (Arrêt immédiat)
- **Q** : Shutdown (Fermeture du système)

## 📊 Monitoring
Visualiser l'état du drone :
```bash
ros2 topic echo /drone_status
```

---
*Matériel : Dell Latitude 7400 | OS : Ubuntu 24.04 (Noble) | Middleware : ROS 2 Jazzy*
