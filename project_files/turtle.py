import random
from animal import Animal
from position import Position

class Turtle(Animal):
    def __init__(self, position, world):
        super().__init__(2, 1, position, 0, world)

    def get_name(self):
        return "Turtle"

    def get_symbol(self):
        return "T"

    def get_color(self):
        return "darkgreen"

    def create_new_organism(self, position):
        return Turtle(position, self.world)

    def action(self):
        chance_for_movement = random.randint(0, 99)
        if chance_for_movement < 25: #25% chances for movement in one turn
            super().action()

    def deflects_attack(self, other):
        if other.strength < 5:
            self.world.add_log(self.get_name() + " contr attacks " + other.get_name())
            other.position = Position(other.old_x,other.old_y)
            return True
        return False