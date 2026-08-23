from entities import Rock, Tree, Grass, Predator, Herbivore, Creature
from random import randint

class Actions:
    def __init__(self, game_map, pathfinder_obj):
        self.map = game_map
        self.pathfinder = pathfinder_obj
        self.init_environment(Tree, 12)
        self.init_environment(Grass, 40)
        self.init_environment(Rock, 12)
        self.init_creatures(Predator, 12, self.pathfinder)
        self.init_creatures(Herbivore, 36, self.pathfinder)



    def next_turn(self) -> None:

        current_grass = self.map.get_entities_by_type(Grass)
        current_herbivores = self.map.get_entities_by_type(Herbivore)
        current_predators = self.map.get_entities_by_type(Predator)

        if len(current_grass) < 13:
            self.init_environment(Grass, 2)

        if len(current_herbivores) < 18:
            self.init_creatures(Herbivore, 2, self.pathfinder)

        if len(current_predators) < 6:
            self.init_creatures(Predator, 2, self.pathfinder)

        creatures = self.map.get_entities_by_type(Creature)


        for creature in creatures:
            creature.make_move()


    def init_environment(self, entity: type["Entity"], amount: int) -> None:
        while amount != 0:
            x = randint(0, self.map.width - 1)
            y = randint(0, self.map.height - 1)
            random_coords = (x, y)
            if not self.map.has_entity(random_coords):
                environment = entity(random_coords, self.map)

                self.map.add_entity(environment, random_coords)
                amount -= 1

    def init_creatures(self, creature: type["Creature"], amount: int, pathfinder) -> None:
        while amount != 0:
            x = randint(0, self.map.width - 1)
            y = randint(0, self.map.height - 1)
            random_coords = (x, y)
            if not self.map.has_entity(random_coords):
                new_creature = creature(random_coords, self.map, pathfinder)

                self.map.add_entity(new_creature, random_coords)
                amount -=1
