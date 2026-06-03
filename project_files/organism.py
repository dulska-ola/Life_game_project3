from abc import ABC,abstractmethod

class Organism(ABC):
    def __init__(self,strength,initiative,position,age,world):
        self.strength = strength
        self.initiative = initiative
        self.position = position
        self.old_x = position.x
        self.old_y = position.y
        self.age = age
        self.is_alive = True
        self.world = world 

    @abstractmethod
    def create_new_organism(self,position):
        pass

    @abstractmethod
    def action(self):
        pass
    
    @abstractmethod
    def collision(self, other):
        pass

    @abstractmethod
    def get_name(self):
        pass

    @abstractmethod
    def get_color(self):
        pass

    @abstractmethod
    def get_symbol(self):
        pass

    @abstractmethod
    def is_animal(self):
        pass

    def get_older(self):
        self.age += 1

    def deflects_attack(self, other):
        return False

    def escapes_attack(self, other):
        return False

    def apply_special_effect(self, other):
        pass

    def increase_strength(self, value):
        self.strength += value