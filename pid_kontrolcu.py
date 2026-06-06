#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class PIDController:
    def __init__(self):
        rospy.init_node('pid_controller_node', anonymous=True)
        
        self.cmd_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        self.odom_sub = rospy.Subscriber('/odom', Odometry, self.odom_callback)
        
        self.current_x = 0.0
        self.target_x = 2.0  
        
        self.kp = 0.5
        self.ki = 0.01
        self.kd = 0.1
        
        self.prev_error = 0.0
        self.integral = 0.0
        
        self.rate = rospy.Rate(10) # Döngü frekansı: 10 Hz
        self.dt = 0.1 # Zaman farkı (1/10 Hz)

    def odom_callback(self, msg):
        self.current_x = msg.pose.pose.position.x

    def run(self):
        cmd = Twist()
        while not rospy.is_shutdown():
            error = self.target_x - self.current_x
            
            if abs(error) < 0.05:
                cmd.linear.x = 0.0
                self.cmd_pub.publish(cmd)
                rospy.loginfo("Hedefe ulaşıldı ve duruldu!")
                break

            self.integral += error * self.dt
            derivative = (error - self.prev_error) / self.dt
            
            control_signal = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)
            
            cmd.linear.x = max(min(control_signal, 0.5), -0.5)
            cmd.angular.z = 0.0
            
            self.cmd_pub.publish(cmd)
            self.prev_error = error
            self.rate.sleep()

if __name__ == '__main__':
    try:
        pid = PIDController()
        pid.run()
    except rospy.ROSInterruptException:
        pass

