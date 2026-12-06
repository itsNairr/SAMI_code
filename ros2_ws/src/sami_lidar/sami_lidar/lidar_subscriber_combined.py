import rclpy # allows the script to communciate with ROS2
import numpy as np
from rclpy.node import Node
from sensor_msgs.msg import LaserScan #message type that i published by LMS1xx
from rclpy.qos import qos_profile_sensor_data #provides the communication settings 
from geometry_msgs.msg import Twist
from sensor_msgs.msg import PointCloud2
from std_msgs.msg import Header
from rclpy.executors import SingleThreadedExecutor



#an attibute is a variable that belons to an object

class LidarSubscriber(Node):     # use the functionality of node 

    def __init__(self, node_name, topic_name, lidar_placement): #anytime you create a clas ie ___= LidarSubsriber(), this section will run
        super().__init__(node_name) #create node
        
                                        # message type, topic name, function to run when the data arrives, communication settings 
        self.subscription=self.create_subscription(LaserScan, topic_name, 
                                                    lambda msg: self.scan_callback(msg, lidar_placement), qos_profile_sensor_data)
        self.stop_dist_LiDAR_publisher = self.create_publisher(Twist, 'LiDAR_stop/cmd_vel', 10)

        #creat subscriber to cmd_vel so we know what direction the robot is running so we know what node to run
        self.husky_speed=None #no command was received yet, better to use it than 0 for troubleshooting
        self.cmd_vel_subscription=self.create_subscription(Twist, "/cmd_vel", self.cmd_vel_callback,5)
        #self.depth_publisher = self.create_publisher(PointCloud2, 'LiDAR_points', 10)
    
        #call self.scan_callback anytime new data arrives and give it the message 

    def cmd_vel_callback(self,msg):
        self.husky_speed=msg.linear.x

    def scan_callback(self,msg, lidar_placement):
        distance = np.array(msg.ranges)
        number_of_measurements_array = np.arange(len(distance))
        angle = msg.angle_min + number_of_measurements_array * msg.angle_increment
        cartesian_coord = np.zeros((len(distance), 2))
        cartesian_coord[:,0]=distance*np.cos(angle) #x
        cartesian_coord[:,1]=distance*np.sin(angle) #y

        speed = self.husky_speed
        if speed is None:
            return

        #points_3d = [[x, y, 0.0] for x, y in cartesian_coord]
        #LiDAR_coord=PointCloud2()
        #LiDAR_msg=LiDAR_coord.create_cloud_xyz32(header, points_3d)

        count_front=0
        count_rear=0

        for i in range(len(distance)):
            if np.deg2rad(-2) < angle[i] < np.deg2rad(2):
                if distance[i]<1:
                    #only stop the robot if it is going forwards and sees something in the forward Lidar, if it detacts something in the rear while going forwards keep going  
                    if speed>0 and lidar_placement == "Front LiDAR":
                        count_front += 1
                        #self.get_logger().info(f'LiDAR Distance:{distance[i]} Angle: {np.rad2deg(angle[i])}')
                    else:
                        count_front=0
                    #only stop the robot if it is going backwards and sees something in the rear Lidar 
                    if speed < 0 and lidar_placement == "Rear LiDAR":
                        count_rear += 1
                    else:
                        count_rear=0

        if count_front > 0 or count_rear>0:
            self.get_logger().info(f'{lidar_placement}: Do not proceed')
            #also now need to check if its a person or not
            stop_msg = Twist()
            #stop forward/back motion
            stop_msg.linear.x = 0.0
            #stop rotational motion
            stop_msg.angular.z = 0.0
            self.stop_dist_LiDAR_publisher.publish(stop_msg)
        elif count_front ==0 and count_rear ==0:
            self.get_logger().info(f'{lidar_placement}:  Safe to Proceed')

def main(args=None):
    rclpy.init(args=args) #initializes ROS 2 


# create objects for the nodes. 
    front_node = LidarSubscriber("front_lidar_subscriber", "/scan", "Front LiDAR")
    rear_node = LidarSubscriber("rear_lidar_subscriber", "/scan_2", "Rear LiDAR")

    executor = SingleThreadedExecutor()
    executor.add_node(front_node)
    executor.add_node(rear_node)

    try:
        executor.spin() #keeps both nodes running
    finally: #terminate nodes 
        executor.shutdown() 
        front_node.destroy_node()
        rear_node.destroy_node()
        rclpy.try_shutdown()

if __name__ == '__main__':
    main()