from commande import GiftOrderCommand
from livraison import ReindeerDelivery
from pere_noel import SantaClausFacade

facade = SantaClausFacade()
strategy = ReindeerDelivery()
command = GiftOrderCommand(facade)
command.execute("toy", strategy)