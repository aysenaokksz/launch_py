from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('hiz1', default_value='1.0'),
        DeclareLaunchArgument('hiz2', default_value='2.0'),

        Node(package='turtlesim', executable='turtlesim_node', namespace='kt1'),
        Node(package='turtlesim', executable='turtlesim_node', namespace='kt2'),

        Node(package='launch_py', executable='daire_param', namespace='kt1',
             parameters=[{'linear_x': LaunchConfiguration('hiz1'),
                          'angular_z': 0.5}]),
        Node(package='launch_py', executable='daire_param', namespace='kt2',
             parameters=[{'linear_x': LaunchConfiguration('hiz2'),
                          'angular_z': 1.0}]),
    ])
