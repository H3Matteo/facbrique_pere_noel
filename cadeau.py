class Gift:
    def description(self):
        pass
class Toy(Gift):
    def description(self):
        return "Toy"
class Book(Gift):
    def description(self):
        return "Book"
class VideoGame(Gift):
    def description(self):
        return "Video Game"
class GiftFactory:
    @staticmethod
    def create_gift(gift_type):
        if gift_type == "toy":
            return Toy()
        if gift_type == "book":
            return Book()
        if gift_type == "videogame":
            return VideoGame()
        raise ValueError("Unknown gift type")