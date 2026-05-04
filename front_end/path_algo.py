from collections import deque

class Pathfinder:
    def __init__(self, grid):
        self.grid = grid
        self.width = len(grid[0])
        self.height = len(grid)

    def get_points_from_string(self, entry, path_string):
        """Converts 'SWSES' to [(x,y), (x,y), ...]"""
        points = []
        direction_map = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
        cx, cy = entry if entry else (0, 0)
        points.append((cx, cy))
        
        for char in path_string.upper():
            if char in direction_map:
                dx, dy = direction_map[char]
                cx, cy = cx + dx, cy + dy
                points.append((cx, cy))
        return points

    def find_bfs_path(self, start, end):
        """Standard BFS algorithm to find path if string is missing"""
        queue = deque([(start, [start])])
        visited = {start}
        
        while queue:
            (x, y), path = queue.popleft()
            if (x, y) == end:
                return path
            
            for nx, ny in self._get_neighbors(x, y):
                if (nx, ny) not in visited:
                    visited.add((nx, ny))
                    queue.append(((nx, ny), path + [(nx, ny)]))
        return []

    def _get_neighbors(self, x, y):
        cell = self.grid[y][x]
        res = []
        if not (cell & 1) and y > 0: res.append((x, y - 1))
        if not (cell & 2) and x < self.width - 1: res.append((x + 1, y))
        if not (cell & 4) and y < self.height - 1: res.append((x, y + 1))
        if not (cell & 8) and x > 0: res.append((x - 1, y))
        return res
