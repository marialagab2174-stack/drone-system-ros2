from launch import LaunchDescription
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('drone_controller'),
        'config',
        'drone_params.yaml'
    )

    return LaunchDescription([
        Node(
            package='drone_controller',
            executable='teleop_node',
            name='drone_commander',
            output='screen',
            parameters=[config]
        )
    ])
