from .creature import Creature
from .environment import Grass


class Herbivore(Creature):
    def __init__(self, coordinates, map_obj, pathfinder, speed=2, hp=12, icon="🐔", max_hp=50,):
        super().__init__(coordinates=coordinates, speed=speed, hp=hp, map_obj=map_obj, icon=icon, pathfinder=pathfinder)
        self.max_hp = max_hp


    def eat_food(self, target_coords: tuple[int, int]) -> None:
        target = self.map.get_entity(target_coords)
        self.hp = min(self.hp + target.hp, self.max_hp)
        target.hp = 0


    def food_search(self) -> tuple[int, int] | None:
        return self.map.get_closest_entity(self.coordinates, Grass)


    def predator_search(self) -> tuple[int, int] | None:
        from .predator import Predator

        wolves_list = self.map.get_coordinates_by_type(Predator)
        neighbor_cells = self.map.get_neighbors(self.coordinates)
        wolves_around = [wolf for wolf in wolves_list if wolf in neighbor_cells]

        if wolves_around:
            return wolves_around[0]

        return None


    def make_move(self) -> None:
        if not self.is_alive():
            self.creature_death()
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

            self.hunger_damage()
            if not self.is_alive():
                self.creature_death()
        else:
            super().make_move()