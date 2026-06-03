from animal import Animal

class Wolf(Animal):
    def __init__(self, position, world):
        super().__init__(9, 5, position, 0, world)

    def get_name(self):
        return "Wolf"

    def get_symbol(self):
        return "W"

    def get_color(self):
        return "gray"

    def create_new_organism(self, position):
        return Wolf(position, self.world)