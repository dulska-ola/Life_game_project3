import random
import tkinter as tk
from tkinter import messagebox

from world_sq_hex import SquareWorld, HexWorld
from position import Position
from human import Human
from wolf import Wolf
from sheep import Sheep
from fox import Fox
from turtle import Turtle
from antelope import Antelope
from cybersheep import CyberSheep
from grass import Grass
from sowthistle import SowThistle
from guarana import Guarana
from belladonna import Belladonna
from sosnowsky import Sosnowsky
from gui import GameWindow

def spawn_organisms(world, name, amount):
    spawned = 0
    while spawned < amount:
        random_pos = world.get_random_free_position()
        if random_pos is None:
            print("No place for " + name)
            break
            
        new_org = None
        if name == "Wolf": new_org = Wolf(random_pos, world)
        elif name == "Sheep": new_org = Sheep(random_pos, world)
        elif name == "Fox": new_org = Fox(random_pos, world)
        elif name == "Turtle": new_org = Turtle(random_pos, world)
        elif name == "Antelope": new_org = Antelope(random_pos, world)
        elif name == "CyberSheep": new_org = CyberSheep(random_pos, world)
        elif name == "Grass": new_org = Grass(random_pos, world)
        elif name == "SowThistle": new_org = SowThistle(random_pos, world)
        elif name == "Guarana": new_org = Guarana(random_pos, world)
        elif name == "Belladonna": new_org = Belladonna(random_pos, world)
        elif name == "Sosnowsky": new_org = Sosnowsky(random_pos, world)
        
        if new_org is not None:
            world.add_organism(new_org)
            spawned += 1

def main():
    root = tk.Tk()
    root.withdraw() # Ukrywa główne okno do czasu dokonania wyboru
    
    # Zapytanie o świat
    choice = messagebox.askyesno("Initialisation", "Do you want to play in Hexagonal world?\n(Yes = Hex, No = Square)")
    
    width = 20
    height = 20
    
    if choice:
        my_world = HexWorld(width, height)
    else:
        my_world = SquareWorld(width, height)
        
    human_pos = my_world.get_random_free_position()
    if human_pos is not None:
        my_world.add_organism(Human(human_pos, my_world))
        
    # Spawnowanie reszty
    spawn_organisms(my_world, "Wolf", random.randint(1, 5))
    spawn_organisms(my_world, "Sheep", random.randint(1, 5))
    spawn_organisms(my_world, "Fox", random.randint(1, 2))
    spawn_organisms(my_world, "Turtle", random.randint(1, 2))
    spawn_organisms(my_world, "Antelope", random.randint(1, 2))
    spawn_organisms(my_world, "CyberSheep", random.randint(1, 2))
    
    spawn_organisms(my_world, "Grass", random.randint(4, 13))
    spawn_organisms(my_world, "SowThistle", random.randint(4, 13))
    spawn_organisms(my_world, "Guarana", random.randint(1, 2))
    spawn_organisms(my_world, "Belladonna", random.randint(1, 2))
    spawn_organisms(my_world, "Sosnowsky", random.randint(1, 2))
    
    # Odpalamy GUI i pętlę Tkintera
    app = GameWindow(my_world, root)
    root.mainloop()

if __name__ == "__main__":
    main()