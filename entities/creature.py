from .entity import Entity
import random
from abc import abstractmethod


class Creature(Entity):
    def __init__(self, coordinates, speed, hp, map_obj, pathfinder, icon=""):
        super().__init__(coordinates=coordinates, map_obj=map_obj, icon=icon)
        self.speed = speed
        self.hp = hp
        self.pathfinder = pathfinder


    def is_alive(self) -> bool:
        return self.hp > 0


    def get_empty_cells(self) -> list[tuple[int, int]]:
        return [way for way in self.map.get_neighbors(self.coordinates) if not self.map.has_entity(way)]


    def move_to_random_empty_cell(self):
        empty_ways = self.get_empty_cells()
        if empty_ways:
            self.map.move_entity(self.coordinates, random.choice(empty_ways))


    def hunger_damage(self):
        self.hp -= 1


    def creature_death(self):
        self.map.remove_entity(self.coordinates)


    @abstractmethod
    def food_search(self):
        pass

    @abstractmethod
    def eat_food(self, target):
        pass


    def make_move(self):
        for _ in range(self.speed):
            target_coords = self.food_search()
            if target_coords is not None:
                path = self.pathfinder.bfs(self.coordinates, target_coords)
                if path is not None:
                    if path:
                        next_step = path[0]

                        if next_step == target_coords:
                            self.eat_food(target_coords)
                            self.map.remove_entity(target_coords)
                            self.map.move_entity(self.coordinates, target_coords)
                        else:
                            self.map.move_entity(self.coordinates, next_step)

                else:
                    self.move_to_random_empty_cell()
            else:
                self.move_to_random_empty_cell()
        self.hunger_damage()
        if not self.is_alive():
            self.creature_death()