class ReindeerDelivery:
    def deliver(self):
        return "Delivered by reindeer"
class SleighDelivery:
    def deliver(self):
        return "Delivered by magic sleigh"
class DroneDelivery:
    def deliver(self):
        return "Delivered by drone"
class ContextDelivery:
    def __init__(self, strategy):
        self.strategy = strategy
    def deliver(self):
        return self.strategy.deliver()