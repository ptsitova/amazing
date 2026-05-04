class Pathfinder:
    """ helper only converts a path string into coordinates.
    """
    def __init__(self, grid):
        self.grid = grid

    def get_points_from_string(self, entry, path_string):
        """Converts SWSES to [(x,y), (x,y)]."""
        points = []
        direction_map = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
        cx, cy = entry if entry else (0, 0)
        points.append((cx, cy))

        for char in (path_string or "").upper():
            if char in direction_map:
                dx, dy = direction_map[char]
                cx, cy = cx + dx, cy + dy
                points.append((cx, cy))
        return points
