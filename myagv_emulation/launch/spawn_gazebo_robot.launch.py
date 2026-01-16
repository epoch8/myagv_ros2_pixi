from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    # Declare launch arguments
    headless = DeclareLaunchArgument(
        "headless",
        default_value="false",
        description="Run Gazebo in headless mode (no GUI)",
    )

    # Get the path to the URDF file
    urdf_file = os.path.join(
        get_package_share_directory("myagv_emulation"), "urdf", "myAGV_gazebo.urdf"
    )

    # Read the URDF file
    with open(urdf_file, "r") as infp:
        robot_desc = infp.read()

    # Determine Gazebo arguments based on headless mode
    gz_args_gui = "-r empty.sdf"  # With GUI but minimal components

    return LaunchDescription(
        [
            headless,
            # Start Gazebo
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    [
                        PathJoinSubstitution(
                            [
                                FindPackageShare("ros_gz_sim"),
                                "launch",
                                "gz_sim.launch.py",
                            ]
                        )
                    ]
                ),
                launch_arguments={
                    "gz_args": gz_args_gui,  # Use GUI version by default
                    "on_exit_shutdown": "true",
                }.items(),
            ),
            # Robot State Publisher
            Node(
                package="robot_state_publisher",
                executable="robot_state_publisher",
                name="robot_state_publisher",
                output="screen",
                parameters=[
                    {"robot_description": robot_desc},
                    {"use_sim_time": True}
                ],
            ),
            # Spawn the robot in Gazebo
            Node(
                package="ros_gz_sim",
                executable="create",
                arguments=["-topic", "robot_description", "-name", "myAGV_gazebo"],
                output="screen",
            ),
            # Bridge between Gazebo and ROS for sensor data and control
            Node(
                package="ros_gz_bridge",
                executable="parameter_bridge",
                arguments=[
                    "/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan",
                    "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
                    "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
                    "/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V",
                ],
                parameters=[
                    {
                        "use_sim_time": True,
                        "lazy": False,
                    }
                ],
                output="screen",
            ),
            # Joint State Publisher (optional, for visualization)
            Node(
                package="joint_state_publisher",
                executable="joint_state_publisher",
                name="joint_state_publisher",
                output="screen",
            ),
        ]
    )
