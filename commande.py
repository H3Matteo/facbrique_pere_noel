class GiftOrderCommand:
    def __init__(self, facade):
        self.facade = facade
    def execute(self, gift_type, delivery_strategy):
        self.facade.prepare_and_deliver_gift(gift_type, delivery_strategy)