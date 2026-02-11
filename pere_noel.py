from cadeau import GiftFactory
from lutin import Elf, Workshop
from personnalisation import GiftWrap, Ribbon, Message
from livraison import ContextDelivery
class SantaClausFacade:
    def __init__(self):
        self.factory = GiftFactory()
        self.workshop = Workshop()

    def prepare_and_deliver_gift(self, gift_type, delivery_strategy):
        gift = self.factory.create_gift(gift_type)
        gift = GiftWrap(gift)
        gift = Ribbon(gift)
        gift = Message(gift, "Ho Ho Ho!")
        delivery_context = ContextDelivery(delivery_strategy)
        self.workshop.register(Elf("Jingle", delivery_context))
        description = gift.description()
        self.workshop.notify(description)
        print(description)
        print(delivery_strategy.deliver())