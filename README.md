# Autonomous Systems Labs

This repository contains two laboratory projects completed as part of the Autonomous Systems course. The studies focus on ROS-based robot communication and Python-based image processing and classification.

## Included Laboratory Projects

### 1. ROS TurtleBot Publisher Lab

This laboratory explores basic ROS1 concepts in a TurtleBot/Gazebo simulation environment. The work includes observing ROS nodes and topics, sending velocity commands, and creating a simple Python publisher node that publishes messages to the `/student_chatter` topic.

Main topics:

- ROS1 nodes and topics
- TurtleBot and Gazebo simulation
- Velocity commands using `/cmd_vel`
- Python publisher node with `rospy`
- Topic observation using `rostopic echo`

[Open ROS TurtleBot Publisher Lab](ros-turtlebot-publisher-lab/README.md)

Example output from the publisher node:

![ROS publisher terminal output](ros-turtlebot-publisher-lab/assets/student_chatter_output.png)

---

### 2. Image Processing and Classification Lab

This laboratory uses Python frameworks for image processing and image classification tasks. The work includes basic preprocessing operations, KNN classification with a small motorcycle/car dataset, and handwritten digit recognition using a CNN trained on MNIST.

Main topics:

- Image loading and preprocessing with OpenCV
- Grayscale conversion, Gaussian blur and Canny edge detection
- Feature extraction and histogram visualization
- KNN classification using a custom image dataset
- CNN classification using PyTorch and MNIST

[Open Image Processing and Classification Lab](image-processing-lab/README.md)

Example preprocessing output:

![Image preprocessing results](image-processing-lab/assets/preprocessing_results.png)

Example CNN prediction output:

![CNN prediction results](image-processing-lab/assets/cnn_predictions.png)

## Repository Contents

- `ros-turtlebot-publisher-lab/`: ROS1 and TurtleBot/Gazebo laboratory project
- `image-processing-lab/`: Image processing, KNN classification and CNN laboratory project
- `.gitignore`: Excludes local editor settings, downloaded datasets and generated model files

## Notes

The ROS laboratory script requires a configured ROS1 environment with `rospy` available.

The image processing laboratory includes a sample image for demonstrating preprocessing operations. The custom dataset used in the KNN experiment is not included in this repository, while the MNIST dataset is downloaded automatically when the CNN script is executed.