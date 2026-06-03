import random
from organism import Organism
from position import Position

class Animal(Organism):
    def __init__(self, strength, initiative, position, age, world):
        super().__init__(strength, initiative, position, age, world)

    def is_animal(self):
        return True

    def action(self):
        possible_moves = self.world.get_free_adjacent_positions(self.position)

        if len(possible_moves) >0:
            random_index = random.randint(0,len(possible_moves)-1)
            new_position = possible_moves[random_index]

            other = self.world.get_organism_at_position(new_position)

            self.old_x = self.position.x
            self.old_y = self.position.y

            if other is None:
                self.position = new_position
            else:
                self.collision(other)
        else:
            self.world.add_log(self.get_symbol() + " has nowhere to go, is waiting.")

    def collision(self, other):
        if self.get_name() == other.get_name():
            neighbours = self.world.get_free_adjacent_positions(self.position)

            for i in range(len(neighbours)):
                position = neighbours[i]

                if self.world.get_organism_at_position(position) is None:
                    baby = self.create_new_organism(position)
                    success = self.world.add_organism(baby)

                    if success:
                        self.world.add_log("New baby " + self.get_name())
                    else:
                        self.world.add_log("No place for a new baby " + self.get_name() + " (limit reached).")
                    return
            return
        
        if other.deflects_attack(self):
            return
        
        if other.escapes_attack(self):
            return
        
        if not other.is_animal():
            other.apply_special_effect(self)
            if self.is_alive == False:
                return
            other.is_alive = False
            self.position = other.position

        else:
            if self.strength >= other.strength:
                self.world.add_log(self.get_name() + " killed " + other.get_name())
                other.is_alive = False
                self.position = other.position

            else:
                self.world.add_log(other.get_name() + " killed " + self.get_name())
                self.is_alive = False 