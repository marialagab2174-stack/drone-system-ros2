# 🛸 Drone Intelligence System (Full Stack)
**Auteur : Maria Lagab** | *Spécialité : Robotique et Systèmes Intelligents*

## 📑 Sommaire
1. [Architecture](#architecture)
2. [Télémétrie](#télémétrie)
3. [Algorithmes de Contrôle](#contrôle)
4. [Installation Rapide](#installation)

## 📂 Architecture
- `drone_controller`: Cerveau de commande (Python).
- `drone_interfaces`: Définitions des bus de données.
- `drone_description`: Modélisation URDF et visualisation 3D.
- `install_and_run.sh`: Script d'automatisation Bash.

## 📊 Télémétrie en temps réel
Le système publie sur les topics suivants :
- `/drone/battery`: Niveau de charge restant.
- `/drone/altitude`: Position verticale en mètres.
- `/cmd_vel`: Vecteur de commande de vol.

## 🛠️ Installation & Déploiement
### Pré-requis
- Ubuntu 24.04 (Noble Numbat)
- ROS 2 Jazzy Jalisco

### Build
```bash
git clone https://github.com/marialagab2174-stack/drone-system-ros2.git
./install_and_run.sh
```

## 🧠 Algorithme de Contrôle
Le contrôleur utilise une boucle de rétroaction simplifiée pour simuler le comportement d'un drone physique, incluant la gestion de l'inertie et la surveillance des ressources énergétiques.

---
*Projet certifié pour Dell Latitude 7400 | ROS 2 Middleware*
