from entities import Rock, Tree, Grass, Predator, Herbivore, Creature
from random import randint
from abc import ABC, abstractmethod

class Action(ABC):

    @abstractmethod
    def perform(self) -> None:
        pass


class SpawnAction(Action):

    def __init__(self, game_map, entity, amount):
        self.map = game_map
        self.entity = entity
        self.amount = amount

    def perform(self) -> None:
        amount = self.amount

        while amount != 0:
            x = randint(0, self.map.width - 1)
            y = randint(0, self.map.height - 1)
            random_coords = (x, y)

            if not self.map.has_entity(random_coords):
                entity = self.create_entity(random_coords)
                self.map.add_entity(entity, random_coords)
                amount -= 1

    @abstractmethod
    def create_entity(self, coordinates):
        pass

class SpawnEnvironment(SpawnAction):

    def create_entity(self, coordinates):
        return self.entity(coordinates, self.map)


class SpawnCreatures(SpawnAction):

    def __init__(self, game_map, creature, amount, pathfinder):
        super().__init__(game_map, creature, amount)
        self.pathfinder = pathfinder

    def create_entity(self, coordinates):
        return self.entity(coordinates, self.map, self.pathfinder)


class MoveCreatures(Action):

    def __init__(self, game_map):
        self.map = game_map


    def perform(self) -> None:
        creatures = self.map.get_entities_by_type(Creature)

        for creature in creatures:
            creature.make_move()


class MaintainEntities(Action):

    def __init__(self, game_map, pathfinder):
        self.map = game_map
        self.pathfinder = pathfinder

    def perform(self) -> None:
        current_grass = self.map.get_entities_by_type(Grass)
        current_herbivores = self.map.get_entities_by_type(Herbivore)
        current_predators = self.map.get_entities_by_type(Predator)

        if len(current_grass) < 13:
            spawn_grass = SpawnEnvironment(self.map, Grass, 2)
            spawn_grass.perform()

        if len(current_herbivores) < 18:
            spawn_herbivore = SpawnCreatures(self.map, Herbivore, 2, self.pathfinder)
            spawn_herbivore.perform()

        if len(current_predators) < 6:
            spawn_predators = SpawnCreatures(self.map, Predator, 2, self.pathfinder)
            spawn_predators.perform()