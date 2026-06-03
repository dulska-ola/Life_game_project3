from plant import Plant

class Guarana(Plant):
    def __init__(self, position, world):
        super().__init__(0, position, world)

    def get_name(self):
        return "Guarana"

    def get_symbol(self):
        return "*"

    def get_color(self):
        return "pink"

    def create_new_organism(self, position):
        return Guarana(position, self.world)

    def apply_special_effect(self, attacker):
        attacker.increase_strength(3)
        self.world.add_log(attacker.get_name() + " ATE GUARANA!!! +3 STRENGTH")