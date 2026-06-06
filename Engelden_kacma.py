#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

class ObstacleAvoidance:
    def __init__(self):

        rospy.init_node('obstacle_avoidance_node', anonymous=True)
       
        self.cmd_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        self.scan_sub = rospy.Subscriber('/scan', LaserScan, self.scan_callback)
        
        self.cmd = Twist()
        self.safe_distance = 0.6  

    def scan_callback(self, msg):
        front_index = len(msg.ranges) // 2
        front_distance = msg.ranges[front_index]
        
        if front_distance > self.safe_distance:
            # Move (İlerle)
            self.cmd.linear.x = 0.2
            self.cmd.angular.z = 0.0
            rospy.loginfo("Yol açık. İlerleniyor...")
        else:
            # Stop & Rotate (Dur ve Dön)
            self.cmd.linear.x = 0.0
            self.cmd.angular.z = 0.5
            rospy.loginfo("Engel! Dönülüyor...")
            
        self.cmd_pub.publish(self.cmd)

    def run(self):
        rospy.spin()

if __name__ == '__main__':
    try:
        node = ObstacleAvoidance()
        node.run()
    except rospy.ROSInterruptException:
        pass

