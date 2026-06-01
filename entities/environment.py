from .entity import Entity


class Rock(Entity):
    def __init__(self, coordinates, map_obj, icon = "🪨"):
        super().__init__(coordinates, map_obj, icon)


class Tree(Entity):
    def __init__(self, coordinates, map_obj, icon = "🌲"):
        super().__init__(coordinates, map_obj, icon)



class Grass(Entity):
    def __init__(self, coordinates, map_obj, icon ="🌿", hp=2):
        super().__init__(coordinates, map_obj, icon)
        self.hp = hp