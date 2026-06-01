from typing import Optional

class Map:
    def __init__(self, height, width):
        self.height = height
        self.width = width
        self._map = {}


    def _is_on_map(self, coords: tuple[int, int]) -> bool:
        return 0 <= coords[0] < self.width and 0 <= coords[1] < self.height


    def add_entity(self, entity: 'Entity', coords: tuple[int, int]) -> None:
        if self._is_on_map(coords):
            self._map[coords] = entity
        else:
            raise IndexError("Координаты выходят за границы карты")


    def del_entity(self, coords: tuple[int, int]) -> None:
        if self.check_cell(coords):
            del self._map[coords]
        else:
            raise KeyError("Нет сущности на данной клетке")


    def check_cell(self, coords: tuple[int, int]) -> bool:
        if self._is_on_map(coords):
            return coords in self._map
        else:
            raise IndexError("Координаты выходят за границы карты")


    def check_entity(self, coords: tuple[int, int]) -> Optional['Entity']:
        if self.check_cell(coords):
            return self._map[coords]


    def move_entity(self, coords: tuple[int, int], new_coords: tuple[int, int]) -> bool:
        if not self.check_cell(new_coords):
            entity = self._map[coords]
            entity.coordinates = new_coords
            self._map[new_coords] = self._map[coords]
            self.del_entity(coords)


