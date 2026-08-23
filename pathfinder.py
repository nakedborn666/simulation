class Pathfinder:
    def __init__(self, map_obj):
        self.map = map_obj

    def get_path_neighbors(self, current_node: tuple[int, int], target_node: tuple[int, int]) -> list[tuple[int, int]]:
        return [target for target in self.map.get_neighbors(current_node) if not self.map.has_entity(target) or target == target_node]


    def bfs(self, start, target):
        queue = [start]
        visited = {start}
        came_from = {start: None}

        while queue:
            current = queue.pop(0)

            if current == target:
                path = []
                while current is not None:
                    path.append(current)
                    current = came_from[current]
                path = path[::-1]
                path = path[1:]
                return path

            neighbors = self.get_path_neighbors(current, target)

            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    came_from[neighbor] = current

        return None





