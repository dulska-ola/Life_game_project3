import random
from organism import Organism
from position import Position

class Plant(Organism):
    def __init__(self, strength, position, world):
        super().__init__(strength, 0, position, 0, world)

    def is_animal(self):
        return False
    
    def collision(self, other):
        pass
    
    def action(self):
        chance = random.randint(0, 99)

        if chance < 5:
            free_spots = self.world.get_free_adjacent_positions(self.position)

            for i in range(len(free_spots)):
                position = free_spots[i]
                
                if self.world.get_organism_at_position(position) is None:
                    baby_plant = self.create_new_organism(position)
                    self.world.add_organism(baby_plant)
                    break