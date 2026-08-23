from .creature import Creature


class Predator(Creature):
    def __init__(self, coordinates, map_obj, pathfinder, speed=3, hp=50, max_hp=60, icon="🐺", attack_damage=15):
        super().__init__(coordinates=coordinates, speed=speed, hp=hp, map_obj=map_obj, icon=icon, pathfinder = pathfinder)
        self.attack_damage = attack_damage
        self.max_hp = max_hp


    def attack(self, enemy) -> None:
        enemy.hp -= self.attack_damage


    def eat_food(self, target_coords: tuple[int, int]) -> None:
        target = self.map.get_entity(target_coords)
        self.attack(target)
        self.hp = min(self.hp + self.attack_damage, self.max_hp)

    def food_search(self) -> tuple[int, int] | None:
        from .herbivore import Herbivore

        return self.map.get_closest_entity(self.coordinates, Herbivore)

