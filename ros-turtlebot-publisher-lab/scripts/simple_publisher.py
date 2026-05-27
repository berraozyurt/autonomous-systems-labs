
import time

import rospy
from std_msgs.msg import String


def main():
    rospy.init_node("simple_text_publisher")
    publisher = rospy.Publisher("/student_chatter", String, queue_size=10)

    counter = 0

    while not rospy.is_shutdown():
        message = f"Hello from ROS Python node! Message number: {counter}"

        rospy.loginfo(message)
        publisher.publish(message)

        counter += 1
        time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass