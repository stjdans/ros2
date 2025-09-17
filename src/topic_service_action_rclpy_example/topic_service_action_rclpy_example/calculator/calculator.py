from rclpy.node import Node
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy, QoSHistoryPolicy
from msg_srv_action_interface_example.msg import ArithmeticArgument
from rclpy.executors import MultiThreadedExecutor


import rclpy


class Calculator(Node):
    def __init__(self):
        super().__init__('calculator')

        self.argument_a = 0.0
        self.argument_b = 0.0
        self.callback_group = ReentrantCallbackGroup()

        self.declare_parameter('qos_depth', 10)
        qos_depth = self.get_parameter('qos_depth').value

        QOS_RKL10V = QoSProfile(
            reliability=QoSReliabilityPolicy.RELIABLE,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=qos_depth,
            durability=QoSDurabilityPolicy.VOLATILE
        )

        self.arithmetic_argument_subscriber = self.create_subscription(
            ArithmeticArgument,
            'arithmetic_argument',
            self.get_arithmetic_argument,
            QOS_RKL10V,
            callback_group=self.callback_group
        )

    def get_arithmetic_argument(self, msg):
        self.argument_a = msg.argument_a
        self.argument_b = msg.argument_b
        
        logger = self.get_logger()
        logger.info('Timestamp of the message: {0}'.format(msg.stamp))
        logger.info('Subscribed argument a:{0}'.format(self.argument_a))
        logger.info('Subscribed argument b:{0}'.format(self.argument_b))


def main(args=None):
    rclpy.init(args=args)
    try:
        calculator = Calculator()
        executor = MultiThreadedExecutor(num_threads=1)
        executor.add_node(calculator)
        try:

            executor.spin()
        except KeyboardInterrupt:
            calculator.get_logger().info('KeyboardInterrupt..')
        finally:
            executor.shutdown()
            calculator.destroy_node()
    finally:
        rclpy.shutdown()

if __name__ == '__main__':
    main()
