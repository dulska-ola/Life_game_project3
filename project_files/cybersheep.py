from animal import Animal

class CyberSheep(Animal):
    def __init__(self, position, world):
        super().__init__(11, 4, position, 0, world)

    def get_name(self):
        return "CyberSheep"

    def get_symbol(self):
        return "C"

    def get_color(self):
        return "cyan"

    def create_new_organism(self, position):
        return CyberSheep(position, self.world)
    
    def find_nearest_sosnowsky(self):
        nearest_sosnowsky = None
        min_distance = 1000
        cyber_x = self.position.x
        cyber_y = self.position.y

        for i in range(len(self.world.organisms)):
            broski = self.world.organisms[i]
            if broski.get_name() == "Sosnowsky" and broski.is_alive:
                distance = abs(broski.position.x - cyber_x) + abs(broski.position.y - cyber_y)
                if distance < min_distance:
                    min_distance = distance
                    nearest_sosnowsky = broski
                    
        return nearest_sosnowsky
    
    def action(self):
        target_sosnowsky = self.find_nearest_sosnowsky()

        if target_sosnowsky is not None:
            neighbors = self.world.get_free_adjacent_positions(self.position)
            if len(neighbors) > 0:
                best_move = neighbors[0]
                min_distance_to_nearest = 1000

                for i in range(len(neighbors)):
                    neighbor_position = neighbors[i]
                    distance = abs(target_sosnowsky.position.x - neighbor_position.x) + abs(target_sosnowsky.position.y - neighbor_position.y)
                    
                    if distance < min_distance_to_nearest:
                        min_distance_to_nearest = distance
                        best_move = neighbor_position

                self.old_x = self.position.x
                self.old_y = self.position.y

                other = self.world.get_organism_at_position(best_move)
                if other is None:
                    self.position = best_move
                else:
                    self.collision(other)
        else:
            #normal sheep when there are no sosnowskies
            super().action()

    def collision(self, other):
        if other.get_name() == "Sosnowsky":
            self.world.add_log("CYBERSHEEPS MISSION ACCOMPLISHED, SOSNOWSKY WENT DOWN")
            other.is_alive = False
            self.position = other.position
        else:
            super().collision(other)