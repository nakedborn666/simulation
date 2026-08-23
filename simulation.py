from map import Map
from actions import Actions
from pathfinder import Pathfinder
import threading
import keyboard
import os
import time


class Simulation:
    def __init__(self):
        self.map = Map(20, 40)
        self.pathfinder = Pathfinder(self.map)
        self.action_manager = Actions(self.map, self.pathfinder)
        self.is_paused = False
        self.is_running = True


    def keyboard_listener(self) -> None:
        while self.is_running:
            keyboard.wait("space")
            self.is_paused = not self.is_paused



    def start_simulation(self) -> None:
        my_thread = threading.Thread(target=self.keyboard_listener, daemon=True)
        my_thread.start()
        while self.is_running:
            if not self.is_paused:
                self.action_manager.next_turn()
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