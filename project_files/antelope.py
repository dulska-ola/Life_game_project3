import random
from animal import Animal
from position import Position

class Antelope(Animal):
    def __init__(self, position, world):
        super().__init__(4, 4, position, 0, world)

    def get_name(self):
        return "Antelope"

    def get_symbol(self):
        return "A"

    def get_color(self):
        return "brown"

    def create_new_organism(self, position):
        return Antelope(position, self.world)
    
    def action(self):
        direction = random.randint(0, 3)
        new_x = self.position.x
        new_y = self.position.y

        if direction == 0:
            new_y -= 2
        elif direction == 1:
            new_y += 2
        elif direction == 2:
            new_x -= 2
        elif direction == 3:
            new_x += 2

        if new_x >= 0 and new_x < self.world.width and new_y >= 0 and new_y < self.world.height:
            new_position = Position(new_x, new_y)
            other = self.world.get_organism_at_position(new_position)

            self.old_x = self.position.x
            self.old_y = self.position.y

            if other is None:
                self.position = new_position
            else:
                self.collision(other)

    def escapes_attack(self, other):
        chance = random.randint(0,99)
        if chance<50:
            free_spots = self.world.get_free_adjacent_positions(self.position)

            real_free_spots = []
            for i in range(len(free_spots)):
                position = free_spots[i]
                if self.world.get_organism_at_position(position) is None:
                    real_free_spots.append(position)

            if len(real_free_spots) > 0:
                self.world.add_log(self.get_name() + " runs away from " + other.get_name())
                escape_position = real_free_spots[0]
                old_antelope_position = self.position

                self.position = escape_position
                other.position = old_antelope_position 
                return True
            return False