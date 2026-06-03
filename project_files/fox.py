import random
from animal import Animal

class Fox(Animal):
    def __init__(self, position, world):
        super().__init__(3, 7, position, 0, world)

    def get_name(self):
        return "Fox"

    def get_symbol(self):
        return "F"

    def get_color(self):
        return "orange"

    def create_new_organism(self, position):
        return Fox(position, self.world)
    
    def action(self):
        safe_spots = []
        neighbours = self.world.get_free_adjacent_positions(self.position)

        for i in range(len(neighbours)):
            position = neighbours[i]
            other = self.world.get_organism_at_position(position)

            if other is None or other.strength <= self.strength:
                safe_spots.append(position)

        if len(safe_spots) > 0:
            random_index = random.randint(0,len(safe_spots)-1)
            new_position = safe_spots[random_index]

            other = self.world.get_organism_at_position(new_position)

            self.old_x = self.position.x
            self.old_y = self.position.y

            if other is not None:
                self.collision(other)
            else:
                self.position = new_position

        else:
            self.world.add_log(self.get_name() + " is too smart to move now (no safe spots).")