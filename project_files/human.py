from animal import Animal
from position import Position

class Human(Animal):
    def __init__(self, position, world):
        super().__init__(5, 4, position, 0, world)
        self.purification_state = 0
        self.length_of_purification_effect = 5
        self.purification_process = 10
        self.direction = ' '

    def set_direction(self, direction):
        self.direction = direction

    def get_purification_state(self):
        return self.purification_state

    def set_purification_state(self, state):
        self.purification_state = state

    def create_new_organism(self, position):
        return None

    def get_name(self):
        return "Human"

    def get_symbol(self):
        return "H"

    def get_color(self):
        if self.purification_state >= self.length_of_purification_effect:
            return "magenta"
        return "blue"
    
    def handle_superman_aura(self):
        neighbours = self.world.get_aura_neighbours(self.position)
        for i in range(len(neighbours)):
            position = neighbours[i]
            neighbour = self.world.get_organism_at_position(position)
            if neighbour is not None:
                self.world.add_log(neighbour.get_name() + " KILLED BY SUPERMAN")
                neighbour.is_alive = False

    def action(self):
        if self.direction == 'p' or self.direction == 'P':
            if self.purification_state == 0:
                self.purification_state = self.purification_process
                self.world.add_log("SUPERMAN MODE ACTIVATED!")
            else:
                self.world.add_log("Purification is on cooldown! Wait " + str(self.purification_state) + " turns.")
            self.direction = ' '

        final_x = self.position.x
        final_y = self.position.y

        if self.direction == 'w' or self.direction == 'W':
            final_y -= 1
        elif self.direction == 's' or self.direction == 'S':
            final_y += 1
        elif self.direction == 'a' or self.direction == 'A':
            final_x -= 1
        elif self.direction == 'd' or self.direction == 'D':
            final_x += 1

        self.direction = ' '

        if final_x >= 0 and final_x < self.world.width and final_y >= 0 and final_y < self.world.height:
            if final_x != self.position.x or final_y != self.position.y:
                new_position = Position(final_x, final_y)
                other = self.world.get_organism_at_position(new_position)

                self.old_x = self.position.x
                self.old_y = self.position.y

                if other is None:
                    self.position = new_position
                else:
                    self.collision(other)

        if self.purification_state >= self.length_of_purification_effect:
            self.handle_superman_aura()
        
        if self.purification_state > 0:
            self.purification_state -= 1