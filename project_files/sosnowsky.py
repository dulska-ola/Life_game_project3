from plant import Plant

class Sosnowsky(Plant):
    def __init__(self, position, world):
        super().__init__(10, position, world)

    def get_name(self):
        return "Sosnowsky"

    def get_symbol(self):
        return "$"

    def get_color(self):
        return "darkmagenta"

    def create_new_organism(self, position):
        return Sosnowsky(position, self.world)

    def kill_all_animals_around(self):
        neighbours = self.world.get_aura_neighbours(self.position)
        for i in range(len(neighbours)):
            position = neighbours[i]
            neighbour = self.world.get_organism_at_position(position)
            if neighbour is not None:
                if neighbour.is_animal() and neighbour.get_name() != "CyberSheep":
                    self.world.add_log(neighbour.get_name() + " KILLED BY SOSNOWSKY")
                    neighbour.is_alive = False

    def action(self):
        self.kill_all_animals_around()
        super().action()

    def apply_special_effect(self, other):
        if other.get_name() != "CyberSheep":
            self.world.add_log(other.get_name() + " KILLED BY " + self.get_name())
            other.is_alive = False
        self.is_alive = False