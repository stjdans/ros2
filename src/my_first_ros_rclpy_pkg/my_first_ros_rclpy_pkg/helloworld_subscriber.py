import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile
from std_msgs.msg import String

class HelloworldSubscriver(Node):
    def __init__(self):
        super().__init__('Helloworld_subscriber')
        qos_profile = QoSProfile(depth=10)
        self.helloworld_subscriver = self.create_subscription(
            String,
            'helloworld',
            self.subscrive_topic_message,
            qos_profile
        )

    def subscrive_topic_message(self, msg):
        self.get_logger().info('Received message: {0}'.format(msg.data))
    
def main(args=None):
    rclpy.init(args=args)
    node = HelloworldSubscriver()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('Keyboard Interrupt (SIGNT)')
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()

