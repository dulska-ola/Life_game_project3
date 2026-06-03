from plant import Plant

class Grass(Plant):
    def __init__(self, position, world):
        super().__init__(0, position, world)

    def get_name(self):
        return "Grass"

    def get_symbol(self):
        return ","

    def get_color(self):
        return "lightgreen"

    def create_new_organism(self, position):
        return Grass(position, self.world)