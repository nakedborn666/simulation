from .entity import Entity
import random
from collections import deque


class Creature(Entity):
    def __init__(self, coordinates, speed, hp, map_obj, icon=""):
        super().__init__(coordinates=coordinates, map_obj=map_obj, icon=icon)
        self.speed = speed
        self.hp = hp


    @staticmethod
    def possible_ways(coords: tuple[int, int]) -> list[tuple[int, int]]:
        current_x, current_y = coords
        neighbors = [(current_x + 1, current_y), (current_x - 1, current_y), (current_x, current_y + 1),
                         (current_x, current_y - 1)]
        return neighbors


    def check_status(self) -> bool:
        if self.hp > 0:
            return True


    def get_empty_cells(self) -> list[tuple[int, int]]:
        valid_ways = []
        for way in self.possible_ways(self.coordinates):
            try:
                if not self.map.check_cell(way):
                    valid_ways.append(way)
            except IndexError:
                continue
        return valid_ways


    def get_path_neighbors(self, current_node: tuple[int, int], target_node: tuple[int, int]) -> list[tuple[int, int]]:
        valid_targets = []

        for target in self.possible_ways(current_node):
            try:
                if not self.map.check_cell(target):
                    valid_targets.append(target)
                elif target == target_node:
                    valid_targets.append(target)
            except IndexError:
                continue

        return valid_targets


    def pathfinder(self, start: tuple[int, int], target: tuple[int, int]) -> list[tuple[int, int]] | None:
        queue = deque()
        queue.append(start)

        visited = set()
        visited.add(start)

        came_from = {start: None}

        while queue:
            current = queue.popleft()

            if current == target:
                path = []
                while current is not None:
                    path.append(current)
                    current = came_from[current]
                path = path[::-1]
                path = path[1:]
                return path

            neighbors = self.get_path_neighbors(current, target)
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    came_from[neighbor] = current
        return None


    def move_to_random_empty_cell(self):
        empty_ways = self.get_empty_cells()
        if empty_ways:
            self.map.move_entity(self.coordinates, random.choice(empty_ways))


    def make_move(self) -> None:
        if not self.check_status():
            return
        for _ in range(self.speed):
            target_coords = self.food_search()

            if self.check_status():
                if not target_coords:
                    self.move_to_random_empty_cell()
                    continue

                path = self.pathfinder(self.coordinates, target_coords)

                if not path:
                    self.move_to_random_empty_cell()
                    continue

                next_step = path[0]

                if next_step != target_coords:
                    self.map.move_entity(self.coordinates, next_step)
                    continue

                self.eat_food(target_coords)
                target = self.map.check_entity(target_coords)

                if target.hp < 1:
                    self.map.del_entity(target_coords)
                    self.map.move_entity(self.coordinates, target_coords)

        self.hp -= 1
        if self.hp < 1:
            self.map.del_entity(self.coordinates)