import math

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped
from sensor_msgs.msg import LaserScan


class ObstacleAvoidance(Node):

    def __init__(self):
        super().__init__('obstacle_avoidance')

        self.publisher = self.create_publisher(TwistStamped, '/cmd_vel', 10)

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.safe_distance = 0.6

        self.get_logger().info('Reactive obstacle avoidance node started.')

    def scan_callback(self, scan_msg):
        cmd = TwistStamped()
        cmd.header.stamp = self.get_clock().now().to_msg()
        cmd.header.frame_id = 'base_link'

        # Front sector only: first 30 and last 30 beams (about ±30 degrees around 0 rad)
        front = list(scan_msg.ranges[:30]) + list(scan_msg.ranges[-30:])

        # +inf means no return (clear), -inf means too close; NaN is ignored
        valid_ranges = [r for r in front
                        if r >= scan_msg.range_min or r == -math.inf]

        if len(valid_ranges) == 0:
            # Publish a zero velocity so the robot does not keep its last command
            self.get_logger().warn('No valid LiDAR ranges, stopping.')
            self.publisher.publish(cmd)
            return

        min_distance = min(valid_ranges)

        if min_distance < self.safe_distance:
            cmd.twist.linear.x = 0.0
            cmd.twist.angular.z = 0.5
            self.get_logger().info(
                f'Obstacle detected at {min_distance:.2f} m -> turning'
            )
        else:
            cmd.twist.linear.x = 0.2
            cmd.twist.angular.z = 0.0
            self.get_logger().info(
                f'Path clear, nearest obstacle: {min_distance:.2f} m -> moving forward'
            )

        self.publisher.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidance()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
