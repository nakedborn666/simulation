from .creature import Creature
from .environment import Grass


class Herbivore(Creature):
    def __init__(self, coordinates, map_obj, speed=2, hp=12, icon="🐔", max_hp=50):
        super().__init__(coordinates=coordinates, speed=speed, hp=hp, map_obj=map_obj, icon=icon)
        self.max_hp = max_hp


    def eat_food(self, target_coords: tuple[int, int]) -> None:
        target = self.map.check_entity(target_coords)
        target.hp = 0
        self.hp = min(self.hp + target.hp, self.max_hp)


    def food_search(self) -> list[tuple[int, int]] | None:
        for target_coords in self.map._map:
            if isinstance(self.map.check_entity(target_coords), Grass):
                return target_coords
        return None


    def predator_search(self) -> list[tuple[int, int]] | None:
        from .predator import Predator
        x, y = self.coordinates
        min_width, max_width = x - 4, x + 4
        min_height, max_height = y - 4, y + 4
        wolves_around = []
        for i in range(min_width, max_width + 1):
            for j in range(min_height, max_height + 1):
                if self.map._is_on_map((i, j)):
                    if isinstance(self.map.check_entity((i, j)), Predator):
                        wolves_around.append((i, j))

        if wolves_around:
            closest_wolf = None
            min_distance = 999
            for wolf in wolves_around:
                x1, y1 = wolf
                distance = abs(x - x1) + abs(y - y1)
                if distance < min_distance:
                    min_distance = distance
                    closest_wolf = wolf
            return closest_wolf
        return None


    def make_move(self) -> None:
        if self.hp < 1:
            return
        predator_coords = self.predator_search()
        if predator_coords:
            for _ in range(self.speed):
                possible_outs = self.get_empty_cells()
                max_distance = 0
                best_cell = None
                for out in possible_outs:
                    x1, y1 = out
                    x2, y2 = predator_coords
                    distance = abs(x1 - x2) + abs(y1 - y2)
                    if distance > max_distance:
                        max_distance = distance
                        best_cell = out
                if best_cell:
                    self.map.move_entity(self.coordinates, best_cell)
        else:
            super().make_move()
