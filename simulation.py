from map import Map
from actions import *
from pathfinder import Pathfinder
import threading
import keyboard
import os
import time


class Simulation:
    def __init__(self):
        self.map = Map(20, 40)
        self.pathfinder = Pathfinder(self.map)
        self.is_paused = False
        self.is_running = True
        self.init_actions = [
            SpawnEnvironment(self.map, Tree, 12),
            SpawnEnvironment(self.map, Grass, 40),
            SpawnEnvironment(self.map, Rock, 12),
            SpawnCreatures(self.map, Predator, 12, self.pathfinder),
            SpawnCreatures(self.map, Herbivore, 36, self.pathfinder)
        ]

        self.turn_actions = [
            MaintainEntities(self.map, self.pathfinder),
            MoveCreatures(self.map)
        ]


    def pause_simulation(self) -> None:
        while self.is_running:
            keyboard.wait("space")
            self.is_paused = not self.is_paused



    def start_simulation(self) -> None:
        for action in self.init_actions:
            action.perform()

        my_thread = threading.Thread(target=self.pause_simulation, daemon=True)
        my_thread.start()

        while self.is_running:
            if not self.is_paused:

                for action in self.turn_actions:
                    action.perform()

                self.render_map()

            time.sleep(0.3)


    def render_map(self) -> None:
        os.system('cls')
        for y in range(self.map.height):
            for x in range(self.map.width):
                entity = self.map.get_entity((x, y))
                if entity:
                    print(entity.icon, end="")
                else:
                    print(".", end='')
            print()