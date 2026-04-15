from launch import LaunchDescription
from launch.actions import ExecuteProcess
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    urdf_file = os.path.join(
        get_package_share_directory('burger_description'),
        'urdf',
        'burger.urdf.xacro'
    )

    return LaunchDescription([
        ExecuteProcess(
            cmd=['ros2', 'run', 'gazebo_ros', 'spawn_entity.py', '-file', urdf_file, '-entity', 'burger_robot'],
            output='screen'
        )
    ])
