from abc import ABC, abstractmethod
import random
from position import Position

class World(ABC):
    def __init__(self,width,height):
        self.width = width
        self.height = height
        self.organisms=[]
        self.log_area = None
    
    @abstractmethod
    def get_free_adjacent_positions(self, position):
        pass

    @abstractmethod
    def get_aura_neighbours(self, position):
        pass
        
    @abstractmethod
    def draw_world(self, canvas):
        pass

    def set_log_area(self, log_area):
        self.log_area = log_area

    def add_log(self,message):
        if self.log_area is not None:
            self.log_area.config(state="normal")
            self.log_area.insert("end", message + "\n")
            self.log_area.see("end")
            self.log_area.config(state="disabled")
        else:
            print(message)

    def add_organism(self,organism):
        current_number_one_species = self.count_organisms_of_species(organism.get_symbol())

        if organism.is_animal():
            limit = 5
        else:
            limit=20
        if current_number_one_species < limit:
            self.organisms.append(organism)
            return True
        else:
            return False
    
    def get_random_free_position(self):
        if len(self.organisms) >= self.width * self.height:
            return None
        
        while True:
            random_x = random.randint(0,self.width-1)
            random_y = random.randint(0,self.height - 1)
            position = Position(random_x,random_y)

            if self.get_organism_at_position(position) is None:
                return position
            
    def get_organism_at_position(self,position):
        for i in range(len(self.organisms)):
            organism = self.organisms[i]

            if organism.position == position and organism.is_alive:
                return organism
        return None
    
    def count_organisms_of_species(self,symbol):
        organism_counter = 0
        for i in range(len(self.organisms)):
            organism = self.organisms[i]
            if organism.get_symbol() == symbol:
                organism_counter+=1
        return organism_counter
    
    def make_turn(self):
        for i in range(len(self.organisms)-1):
            for j in range(len(self.organisms)-i-1):
                one = self.organisms[j]
                another = self.organisms[j+1]

                should_we_swap = False
                if one.initiative < another.initiative:
                    should_we_swap = True
                elif one.initiative == another.initiative:
                    if one.age < another.age:
                        should_we_swap = True

                if should_we_swap:
                    self.organisms[j] = another
                    self.organisms[j + 1] = one

        initial_size = len(self.organisms)
        for i in range(initial_size):
            organism = self.organisms[i]
            if organism.is_alive:
                organism.get_older()
                organism.action()

        alive_organisms = []
        for i in range(len(self.organisms)):
            if self.organisms[i].is_alive:
                alive_organisms.append(self.organisms[i])

        self.organisms = alive_organisms