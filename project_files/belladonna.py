from plant import Plant

class Belladonna(Plant):
    def __init__(self, position, world):
        super().__init__(99, position, world)

    def get_name(self):
        return "Belladonna"

    def get_symbol(self):
        return "#"

    def get_color(self):
        return "purple"

    def create_new_organism(self, position):
        return Belladonna(position, self.world)

    def apply_special_effect(self, other):
        self.world.add_log(other.get_name() + " KILLED BY " + self.get_name())
        other.is_alive = False
        self.is_alive = False