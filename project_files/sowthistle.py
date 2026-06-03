import random
from plant import Plant

class SowThistle(Plant):
    def __init__(self, position, world):
        super().__init__(0, position, world)

    def get_name(self):
        return "SowThistle"

    def get_symbol(self):
        return ":"

    def get_color(self):
        return "green"

    def create_new_organism(self, position):
        return SowThistle(position, self.world)

    def action(self):
        #3 chances for spreading
        for i in range(3):
            chance = random.randint(0, 99)
            if chance < 5:
                free_spots = self.world.get_free_adjacent_positions(self.position)
                if len(free_spots) > 0:
                    position = free_spots[0]
                    if self.world.get_organism_at_position(position) is None:
                        baby = self.create_new_organism(position)
                        self.world.add_organism(baby)