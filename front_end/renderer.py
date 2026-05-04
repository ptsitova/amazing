import random

class MazeRenderer:
    def __init__(self, grid):
        self.grid = grid
        self.reset = "\033[0m"
        
        # background colors for regular walls
        pastel_bgs = ["\033[105m", "\033[104m", "\033[102m", "\033[106m"]
        self.wall_token = f"{random.choice(pastel_bgs)}  {self.reset}"
        
        # 42 walls f
        self.special_token = "\033[47m  \033[0m" 
        
        # Path
        self.path_token = "\033[41m  \033[0m"
        
        # Entry/Exit
        self.entry_token = "\033[41m\033[97mEE\033[0m"
        self.exit_token = "\033[41m\033[97mXX\033[0m"

    def render(self, entry, exit_node, path_points):
        h, w = len(self.grid), len(self.grid[0])
        canvas = [["  " for _ in range(w * 2 + 1)] for _ in range(h * 2 + 1)]

        # Drawing walls
        for y in range(h):
            for x in range(w):
                cell = self.grid[y][x]
                
                # Check for 42
                token = self.special_token if cell == 15 else self.wall_token
                
                if cell & 1: self._fill(canvas, y*2, x*2, 1, 3, token)
                if cell & 4: self._fill(canvas, y*2+2, x*2, 1, 3, token)
                if cell & 8: self._fill(canvas, y*2, x*2, 3, 1, token)
                if cell & 2: self._fill(canvas, y*2, x*2+2, 3, 1, token)

        # Drawing path
        for i, (x, y) in enumerate(path_points):
            if 0 <= x < w and 0 <= y < h:
                canvas[y * 2 + 1][x * 2 + 1] = self.path_token
                if i + 1 < len(path_points):
                    nx, ny = path_points[i+1]
                    canvas[y*2+1 + (ny-y)][x*2+1 + (nx-x)] = self.path_token

        # Entry/Exit
        if entry:
            canvas[entry[1]*2+1][entry[0]*2+1] = self.entry_token
        if exit_node:
            canvas[exit_node[1]*2+1][exit_node[0]*2+1] = self.exit_token

        for row in canvas:
            print("".join(row))

    def _fill(self, canvas, r, c, h_range, w_range, token):
        for dr in range(h_range):
            for dc in range(w_range):
                if r+dr < len(canvas) and c+dc < len(canvas[0]):
                    # Priority for 42: don't overwrite special token with regular wall
                    if canvas[r+dr][c+dc] != self.special_token:
                        canvas[r+dr][c+dc] = token
