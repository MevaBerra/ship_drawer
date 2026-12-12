import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    pkg_share = get_package_share_directory('ship_drawer')
    gazebo_ros_share = get_package_share_directory('gazebo_ros')

    models_path = os.path.join(pkg_share, 'models')
    old_path = os.environ.get('GAZEBO_MODEL_PATH', '')
    model_path = models_path + ':' + old_path if old_path else models_path

    world_file = os.path.join(pkg_share, 'worlds', 'sea.world')

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gazebo_ros_share, 'launch', 'gazebo.launch.py')
        ),
        launch_arguments={'world': world_file}.items(),
    )

    return LaunchDescription([
        SetEnvironmentVariable('GAZEBO_MODEL_PATH', model_path),
        gazebo,
    ])