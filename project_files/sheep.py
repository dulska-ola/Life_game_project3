from animal import Animal

class Sheep(Animal):
    def __init__(self, position, world):
        super().__init__(4, 4, position, 0, world)

    def get_name(self):
        return "Sheep"

    def get_symbol(self):
        return "S"

    def get_color(self):
        return "yellow"

    def create_new_organism(self, position):
        return Sheep(position, self.world)