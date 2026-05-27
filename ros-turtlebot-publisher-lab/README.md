# ROS TurtleBot Publisher Lab

This project is a simple ROS1 laboratory exercise developed in a TurtleBot/Gazebo simulation environment. The aim of the study was to explore ROS nodes and topics, observe robot data, send velocity commands, and create a Python publisher node.

The laboratory work was carried out using The Construct robotics environment.

## Laboratory Tasks

During this laboratory, the following tasks were performed:

- Launched a TurtleBot simulation in Gazebo
- Listed active ROS nodes and topics
- Observed robot odometry data from the `/odom` topic
- Examined and used the `/cmd_vel` topic to send velocity commands
- Created a Python publisher node using `rospy`
- Published text messages to the `/student_chatter` topic
- Verified the published data using `rostopic echo`

## Simulation Command

The TurtleBot/Gazebo simulation was launched with:

```bash
roslaunch turtlebot_gazebo main.launch
```

Some of the ROS commands used during the laboratory were:

```bash
rosnode list
rostopic list
rostopic echo /odom
rostopic info /cmd_vel
```

A forward velocity command was sent to the simulated robot with:

```bash
rostopic pub -r 10 /cmd_vel geometry_msgs/Twist "{linear: {x: 0.3, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"
```

## Python Publisher Node

The file `scripts/simple_publisher.py` defines a simple ROS node named `simple_text_publisher`.

The node publishes increasing text messages to:

```text
/student_chatter
```

Example published message:

```text
Hello from ROS Python node! Message number: 1
```

## Running the Publisher Node

This script must be run inside a configured ROS1 environment with `rospy` and `std_msgs` available.

Make the script executable:

```bash
chmod +x scripts/simple_publisher.py
```

Run the publisher node:

```bash
python3 scripts/simple_publisher.py
```

In another terminal, observe the published messages:

```bash
rostopic echo /student_chatter
```

## Output

The following screenshot shows the messages received from the `/student_chatter` topic while the Python publisher node was running:

![Published messages on student_chatter topic](assets/student_chatter_output.png)

## Project Files

- `scripts/simple_publisher.py`: Python ROS publisher node
- `assets/student_chatter_output.png`: Terminal output showing published topic messages

## Technologies Used

- ROS1
- Python
- Gazebo
- TurtleBot simulation
- The Construct robotics environment