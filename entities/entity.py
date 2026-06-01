from abc import ABC, abstractmethod

class Entity(ABC):
    def __init__(self, coordinates, map_obj, icon):
        self.coordinates = coordinates
        self.icon = icon
        self.map = map_obj

