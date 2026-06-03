import tkinter as tk
import math
from position import Position
from world_sq_hex import SquareWorld, HexWorld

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
from human import Human

class GameWindow:
    def __init__(self, world, root):
        self.world = world
        self.root = root
        self.root.deiconify() # Odkrywa okno
        self.root.title("Game of Life by Aleksandra Dulska")
        
        # Parametry rysowania (z Twojej Javy)
        self.cell_size = 25
        self.hex_r = 18
        self.hex_width = math.sqrt(3) * self.hex_r
        self.hex_height = self.hex_r * 1.5
        self.margin_x = 30
        self.margin_y = 30

        self.setup_ui()
        self.draw_world()

    def setup_ui(self):
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(side=tk.LEFT, padx=10, pady=10)

        self.canvas = tk.Canvas(self.main_frame, width=800, height=650, bg="white")
        self.canvas.pack()

        self.root.bind("<Key>", self.key_pressed)
        self.canvas.bind("<Button-1>", self.mouse_clicked)

        self.side_frame = tk.Frame(self.root)
        self.side_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

        # Miejsce na logi
        self.log_area = tk.Text(self.side_frame, width=40, height=35, state="disabled", bg="#f5f5f5")
        self.log_area.pack()
        self.world.set_log_area(self.log_area)

        # Przyciski
        self.btn_frame = tk.Frame(self.side_frame)
        self.btn_frame.pack(pady=10)

        self.next_btn = tk.Button(self.btn_frame, text="Next round", command=self.next_turn)
        self.next_btn.grid(row=0, column=0, padx=5)

        self.save_btn = tk.Button(self.btn_frame, text="Save", command=self.save_game)
        self.save_btn.grid(row=0, column=1, padx=5)

        self.load_btn = tk.Button(self.btn_frame, text="Load", command=self.load_game)
        self.load_btn.grid(row=0, column=2, padx=5)
        
        self.canvas.focus_set()

    def next_turn(self):
        self.world.make_turn()
        self.draw_world()
        self.canvas.focus_set()

    def key_pressed(self, event):
        key = event.keysym.lower()
        direction = ' '

        if key == 'up' or key == 'w': direction = 'w'
        elif key == 'down' or key == 's': direction = 's'
        elif key == 'left' or key == 'a': direction = 'a'
        elif key == 'right' or key == 'd': direction = 'd'
        elif key == 'p': direction = 'p'

        if direction != ' ':
            for i in range(len(self.world.organisms)):
                org = self.world.organisms[i]
                if type(org) is Human and org.is_alive:
                    org.set_direction(direction)
                    break
            self.world.make_turn()
            self.draw_world()
        elif key == 'space' or key == 'return':
            self.world.make_turn()
            self.draw_world()

    def get_hex_center(self, x, y):
        cx = self.margin_x + x * self.hex_width + self.hex_width / 2
        if y % 2 == 1:
            cx += self.hex_width / 2
        cy = self.margin_y + y * self.hex_height + self.hex_r
        return cx, cy

    def get_hex_polygon(self, cx, cy):
        points = []
        for i in range(6):
            angle_deg = 60 * i - 30
            angle_rad = math.radians(angle_deg)
            points.append(cx + self.hex_r * math.cos(angle_rad))
            points.append(cy + self.hex_r * math.sin(angle_rad))
        return points

    def draw_world(self):
        self.canvas.delete("all")
        is_hex = type(self.world) is HexWorld
        
        # 1. Rysowanie siatki
        for x in range(self.world.width):
            for y in range(self.world.height):
                if is_hex:
                    cx, cy = self.get_hex_center(x, y)
                    points = self.get_hex_polygon(cx, cy)
                    self.canvas.create_polygon(points, outline="lightgray", fill="white")
                else:
                    px = self.margin_x + (x * self.cell_size)
                    py = self.margin_y + (y * self.cell_size)
                    self.canvas.create_rectangle(px, py, px + self.cell_size, py + self.cell_size, outline="gray", fill="white")

        # 2. Rysowanie organizmów
        for i in range(len(self.world.organisms)):
            org = self.world.organisms[i]
            if org.is_alive:
                color = org.get_color()
                symbol = org.get_symbol()
                x = org.position.x
                y = org.position.y

                if is_hex:
                    cx, cy = self.get_hex_center(x, y)
                    points = self.get_hex_polygon(cx, cy)
                    self.canvas.create_polygon(points, outline="black", fill=color)
                    self.canvas.create_text(cx, cy, text=symbol, font=("Arial", 12, "bold"))
                else:
                    px = self.margin_x + (x * self.cell_size)
                    py = self.margin_y + (y * self.cell_size)
                    self.canvas.create_rectangle(px, py, px + self.cell_size, py + self.cell_size, outline="black", fill=color)
                    self.canvas.create_text(px + self.cell_size/2, py + self.cell_size/2, text=symbol, font=("Arial", 12, "bold"))

    def create_organism_by_name(self, name, pos):
        if name == "Wolf": return Wolf(pos, self.world)
        elif name == "Sheep": return Sheep(pos, self.world)
        elif name == "Fox": return Fox(pos, self.world)
        elif name == "Turtle": return Turtle(pos, self.world)
        elif name == "Antelope": return Antelope(pos, self.world)
        elif name == "CyberSheep": return CyberSheep(pos, self.world)
        elif name == "Grass": return Grass(pos, self.world)
        elif name == "SowThistle": return SowThistle(pos, self.world)
        elif name == "Guarana": return Guarana(pos, self.world)
        elif name == "Belladonna": return Belladonna(pos, self.world)
        elif name == "Sosnowsky": return Sosnowsky(pos, self.world)
        elif name == "Human": return Human(pos, self.world)
        return None

    def save_game(self):
        try:
            f = open("savegame.txt", "w")
            if type(self.world) is HexWorld:
                f.write(str(self.world.width) + " " + str(self.world.height) + " Hex\n")
            else:
                f.write(str(self.world.width) + " " + str(self.world.height) + " Square\n")
            
            for i in range(len(self.world.organisms)):
                org = self.world.organisms[i]
                if org.is_alive:
                    line = org.get_name() + " " + str(org.position.x) + " " + str(org.position.y) + " " + str(org.strength) + " " + str(org.age)
                    if type(org) is Human:
                        line += " " + str(org.purification_state)
                    f.write(line + "\n")
            f.close()
            self.world.add_log("Game saved")
        except Exception as e:
            self.world.add_log("Error saving game: " + str(e))
        self.canvas.focus_set()

    def load_game(self):
        try:
            f = open("savegame.txt", "r")
            lines = f.readlines()
            f.close()
            
            if len(lines) == 0:
                return
                
            header = lines[0].split()
            w = int(header[0])
            h = int(header[1])
            world_type = header[2]
            
            if world_type == "Hex":
                self.world = HexWorld(w, h)
            else:
                self.world = SquareWorld(w, h)
                
            self.world.set_log_area(self.log_area)
            
            for i in range(1, len(lines)):
                data = lines[i].split()
                if len(data) < 5:
                    continue
                    
                name = data[0]
                pos = Position(int(data[1]), int(data[2]))
                strength = int(data[3])
                age = int(data[4])
                
                org = self.create_organism_by_name(name, pos)
                if org is not None:
                    org.strength = strength
                    org.age = age
                    if name == "Human" and len(data) >= 6:
                        org.purification_state = int(data[5])
                    self.world.organisms.append(org)
                    
            self.draw_world()
            self.world.add_log("Game loaded")
        except Exception as e:
            self.world.add_log("Error loading game: " + str(e))
        self.canvas.focus_set()

    def mouse_clicked(self, event):
        x = event.x
        y = event.y
        grid_x = -1
        grid_y = -1

        if type(self.world) is HexWorld:
            min_dist = 999999.0
            for wx in range(self.world.width):
                for wy in range(self.world.height):
                    cx, cy = self.get_hex_center(wx, wy)
                    dist = math.sqrt((x - cx) * (x - cx) + (y - cy) * (y - cy))
                    if dist < min_dist and dist <= self.hex_r:
                        min_dist = dist
                        grid_x = wx
                        grid_y = wy
        else:
            grid_x = (x - self.margin_x) // self.cell_size
            grid_y = (y - self.margin_y) // self.cell_size

        if grid_x >= 0 and grid_x < self.world.width and grid_y >= 0 and grid_y < self.world.height:
            click_pos = Position(grid_x, grid_y)
            if self.world.get_organism_at_position(click_pos) is None:
                self.show_add_organism_dialog(click_pos, grid_x, grid_y)
        self.canvas.focus_set()

    def show_add_organism_dialog(self, pos, grid_x, grid_y):
        dialog = tk.Toplevel(self.root)
        dialog.title("Adding organism")
        
        options = ["Wolf", "Sheep", "Fox", "Turtle", "Antelope", "CyberSheep",
                   "Grass", "SowThistle", "Guarana", "Belladonna", "Sosnowsky"]
                   
        selected = tk.StringVar(dialog)
        selected.set(options[0])
        
        dropdown = tk.OptionMenu(dialog, selected, *options)
        dropdown.pack(pady=10, padx=20)
        
        def on_add():
            choice = selected.get()
            new_org = self.create_organism_by_name(choice, pos)
            
            if new_org is not None:
                success = self.world.add_organism(new_org)
                if success:
                    self.world.add_log("Player added: " + choice + " at (" + str(grid_x) + ", " + str(grid_y) + ")")
                    self.draw_world()
                else:
                    self.world.add_log("Didn't add " + choice + " - limit reached!")
            dialog.destroy()
            
        btn = tk.Button(dialog, text="Add", command=on_add)
        btn.pack(pady=5)