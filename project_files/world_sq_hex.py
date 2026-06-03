from world import World
from position import Position

class SquareWorld(World):
    def __init__(self,width,height):
        super().__init__(width,height)

    def get_free_adjacent_positions(self, position):
        neighbours = []
        x=position.x
        y=position.y

        dx = [0, 0, -1, 1]
        dy = [-1, 1, 0, 0]

        for i in range(4):
            new_x = x + dx[i]
            new_y = y + dy[i]

            if new_x >= 0 and new_x < self.width and new_y >= 0 and new_y <self.height:
                neighbours.append(Position(new_x, new_y))

        return neighbours
    
    def get_aura_neighbours(self, position):
        neighbours = []
        dx_list = [-1,0,1]
        dy_list = [-1,0,1]

        for i in range(len(dx_list)):
            for j in range(len(dy_list)):
                dx = dx_list[i]
                dy = dy_list[j]

                if dx==0 and dy==0:
                    continue    #we skip the middle

                new_x = position.x + dx
                new_y = position.y + dy

                if new_x >= 0 and new_x < self.width and new_y >= 0 and new_y < self.height:
                    neighbours.append(Position(new_x, new_y))

        return neighbours
    
    def draw_world(self, canvas):
        pass



class HexWorld(World):
    def __init__(self, width, height):
        super().__init__(width, height)

    def get_free_adjacent_positions(self, position):
        neighbours = []
        x = position.x
        y = position.y

        if y%2==0:
            directions = [[-1, -1], [0, -1], [-1, 0], [1, 0], [-1, 1], [0, 1]]
        else:
            directions = [[0, -1], [1, -1], [-1, 0], [1, 0], [0, 1], [1, 1]]

        for i in range(6):
            new_x = x + directions[i][0]
            new_y = y + directions[i][1]

            if new_x >= 0 and new_x < self.width and new_y >= 0 and new_y < self.height:
                neighbours.append(Position(new_x, new_y))

        return neighbours
    
    def get_aura_neighbours(self, position):
        return self.get_free_adjacent_positions(position)
    
    def draw_world(self, canvas):
        pass

