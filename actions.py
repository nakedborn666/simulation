from entities import Rock, Tree, Grass, Predator, Herbivore, Creature
from random import randint

class Actions:
    def __init__(self, game_map):
        self.map = game_map
        self.init_actions(Tree, 12)
        self.init_actions(Grass, 40)
        self.init_actions(Rock, 12)
        self.init_actions(Predator, 12)
        self.init_actions(Herbivore, 36)


    def next_turn(self) -> None:
        living_creatures = [obj for obj in self.map._map.values() if isinstance(obj, Creature)]
        current_grass = [grass for grass in self.map._map.values() if isinstance(grass, Grass)]
        current_herbivore = [chicken for chicken in self.map._map.values() if isinstance(chicken, Herbivore)]
        current_predators = [predator for predator in self.map._map.values() if isinstance(predator, Predator)]

        if len(current_grass) < 13:
            self.init_actions(Grass, 2)

        if len(current_herbivore) < 18:
            self.init_actions(Herbivore, 2)

        if len(current_predators) < 6:
            self.init_actions(Predator, 2)

        for creature in living_creatures:
            creature.make_move()

    def init_actions(self, entity: type["Entity"], amount: int) -> None:
        while amount != 0:
            x = randint(0, self.map.width - 1)
            y = randint(0, self.map.height - 1)
            random_coords = (x, y)
            if not self.map.check_cell(random_coords):
                new_obj = entity(random_coords, self.map)
                self.map.add_entity(new_obj, random_coords)
                amount -= 1