# myAGV Emulation Package

This package contains all the emulation and simulation components for the myAGV robot.

## Overview

The `myagv_emulation` package provides:
- Gazebo simulation launch files
- Gazebo-specific URDF with physics plugins
- Teleop control for simulation
- RViz configuration for visualization

## Package Contents

### Launch Files
- `spawn_gazebo_robot.launch.py` - Spawns the myAGV robot in Gazebo simulation
- `teleop.launch.py` - Provides keyboard teleoperation control

### URDF Files
- `myAGV_gazebo.urdf` - Robot description with Gazebo plugins for simulation

### Configuration Files
- `vis.rviz` - RViz configuration for robot visualization

## Usage

### Starting Gazebo Simulation

To start the full Gazebo simulation with the robot:

```bash
ros2 launch myagv_emulation spawn_gazebo_robot.launch.py
```

To run in headless mode (without GUI):

```bash
ros2 launch myagv_emulation spawn_gazebo_robot.launch.py headless:=true
```

### Teleoperation

To control the robot using keyboard in simulation:

```bash
ros2 launch myagv_emulation teleop.launch.py
```

## Dependencies

This package depends on:
- `myagv_description` - For the base robot description
- `robot_state_publisher` - For publishing robot state
- `joint_state_publisher` - For joint state publishing
- `ros_gz_sim` - Gazebo integration
- `ros_gz_bridge` - ROS-Gazebo communication bridge
- `teleop_twist_keyboard` - Keyboard teleoperation
- `xacro` - URDF macro processing
- `urdf` - URDF support

## Topics

When running the simulation, the following topics are available:
- `/cmd_vel` - Velocity commands for robot control
- `/scan` - LiDAR scan data
- `/odom` - Odometry data
- `/robot_description` - Robot URDF description
- `/joint_states` - Joint state information

## Building

Build the package using colcon:

```bash
colcon build
source install/setup.bash
```