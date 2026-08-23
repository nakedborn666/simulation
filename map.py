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


    def remove_entity(self, coords: tuple[int, int]) -> None:
        if self.has_entity(coords):
            del self._map[coords]




    def move_entity(self, coords: tuple[int, int], new_coords: tuple[int, int]):
        if not self.has_entity(new_coords) and self.has_entity(coords):
            moving_entity = self._map[coords]
            moving_entity.coordinates = new_coords
            self._map[new_coords] = moving_entity
            self.remove_entity(coords)



    def get_entities_by_type(self, entity_type: type) -> list:
        return [obj for obj in self._map.values() if isinstance(obj, entity_type)]


    def get_coordinates_by_type(self, entity_type: type) -> list:
        return [coords for coords, entity in self._map.items() if isinstance(entity, entity_type)]


    def get_closest_entity(self, coords, entity_type):
        entities = self.get_coordinates_by_type(entity_type)

        if not entities:
            return None

        x, y = coords

        return min(entities, key=lambda entity: abs(x - entity[0]) + abs(y - entity[1]))



    def get_neighbors(self, coords):
        current_x, current_y = coords
        possible_ways = [(current_x + 1, current_y), (current_x - 1, current_y), (current_x, current_y + 1),
                     (current_x, current_y - 1)]
        neighbors = [cell for cell in possible_ways if self._is_on_map(cell)]
        return neighbors


    def has_entity(self, coords):
        if self._is_on_map(coords):
            return coords in self._map
        else:
            return False


    def get_entity(self, coords) -> Optional['Entity']:
        if self.has_entity(coords):
            return self._map[coords]



