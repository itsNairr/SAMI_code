import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('gnss_bringup'),
        'config',
        'settings.yaml'
    )

    return LaunchDescription([
        Node(
            package='swiftnav_ros2_driver',
            executable='sbp-to-ros',
            name='swiftnav_ros2_driver',
            output='screen',
            parameters=[config]
        )
    ])
