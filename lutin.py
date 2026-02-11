class Elf:
    def __init__(self, name, delivery_context):
        self.name = name
        self.delivery_context = delivery_context
    def update(self, gift_description):
        print(f"Elf {self.name} notified: {gift_description}")
        result = self.delivery_context.deliver()
        print(f"Delivery result: {result}")

class Workshop:
    def __init__(self):
        self.observers = []
    def register(self, observer):
        self.observers.append(observer)
    def notify(self, gift_description):
        for observer in self.observers:
            observer.update(gift_description)