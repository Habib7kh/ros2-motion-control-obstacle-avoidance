# 06 · Motion Control and Reactive Obstacle Avoidance (TurtleBot3 in Gazebo)

Velocity control and LiDAR inspection on a simulated TurtleBot3 Burger in Gazebo Sim (ROS 2 Jazzy), followed by a first reactive obstacle-avoidance node.

## Status: in progress
This project is **not finished**. The first controller version has a design flaw, the corrected version is not yet evaluated, and the parameter tests were not completed.

## What works
- Gazebo launch with the Burger model, after installing `ros-jazzy-ros-gz`.
- `/cmd_vel` uses `geometry_msgs/msg/TwistStamped` in this setup, not `Twist` as in the lecture slides.
- Manual motion: forward, rotation in place, and curve. Curve radius R = v/ω = 0.2/0.3 ≈ 0.67 m.
- LiDAR analysis: 360 beams, minimum valid reading 0.1217 m.
- Controller loop at about 4 Hz.

## What the first controller got wrong
The first version took the minimum over all 360 beams. Any close reading from the sides forced a turn, so the robot turned in place in every test and never moved forward. The fix is a front-sector check (handle infinite (no-return) readings explicitly, and use left and right sectors to choose the turn direction). That version is written but its evaluation is pending.

## Pending work
- Evaluate the front-sector controller in four situations: facing a wall, near a corner, open space, multiple obstacles. Record speed, stability, collision avoidance and trajectory.
- Test `safe_distance` (0.4 and 0.8 m) and turning speed (0.3 and 1.0 rad/s), then measure rather than predict.
- Repeat the 0.5 m distance test using paired `/odom` and `/clock` readings. The first attempt was not valid.

## Files
| Path | Description |
|------|-------------|
| `report/lab-report.pdf` | Full report, including the failed runs and the error log |
| `reactive_controller.py` | **Not included.** Add your final version here |

## Running it
```bash
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py x_pose:=1.0 y_pose:=2.0
ros2 topic hz /cmd_vel
```
