from .creature import Creature






class Predator(Creature):
    def __init__(self, coordinates, map_obj, speed=3, hp=50, max_hp=60, icon="🐺", attack_damage=15):
        super().__init__(coordinates=coordinates, speed=speed, hp=hp, map_obj=map_obj, icon=icon)
        self.attack_damage = attack_damage
        self.max_hp = max_hp


    def attack(self, enemy) -> None:
        enemy.hp -= self.attack_damage


    def find_herbivore(self) -> list[tuple[int, int]]:
        from .herbivore import Herbivore
        herbivore_cells = []
        for way in self.possible_ways(self.coordinates):
            try:
                if self.map.check_cell(way):
                    if isinstance(self.map.check_entity(way), Herbivore):
                        herbivore_cells.append(way)
            except IndexError:
                continue
        return herbivore_cells


    def eat_food(self, target_coords: tuple[int, int]) -> None:
        target = self.map.check_entity(target_coords)
        self.attack(target)
        self.hp = min(self.hp + target.max_hp, self.max_hp)


    def food_search(self) -> list[tuple[int, int]] | None:
        from .herbivore import Herbivore
        for target_coords in self.map._map:
            if isinstance(self.map.check_entity(target_coords), Herbivore):
                return target_coords
        return None