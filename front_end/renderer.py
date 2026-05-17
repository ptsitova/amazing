# ANSI escape codes for terminal commands
# \033[41m sets the background color to RED
# \033 is the escape code, [ is the separator for the command

class MazeRenderer:
    def __init__(
        self,
        grid: list[list[int]],
        wall_color: str,
        token_42: str = "\033[47m  \033[0m",
        path_token: str = "\033[101m▄▀\033[0m",
        entry_token: str = "\033[41m\033[102m  \033[0m",
        exit_token: str = "\033[41m\033[41m  \033[0m",
    ) -> None:
        """Initialize the renderer with the maze grid and visual tokens."""
        self.grid = grid
        self.wall_token = wall_color
        self.special_token = token_42
        self.path_token = path_token
        self.entry_token = entry_token
        self.exit_token = exit_token

    def render(
        self,
        entry_point: tuple[int, int],
        exit_point: tuple[int, int],
        path_points: list[tuple[int, int]],
    ) -> None:
        # Get the size of maze:
        # grid_height(vert) = size list of lists
        # grid_width(horz) = size list of strs
        grid_height, grid_width = len(self.grid), len(self.grid[0])
        canvas = []
        for _ in range(grid_height * 3 + 1):
            row = []
            for _ in range(grid_width * 3 + 1):
                row.append("  ")
            canvas.append(row)
        # Iterate through every cell in the grid to draw walls
        for row_index in range(grid_height):
            for col_index in range(grid_width):
                cell_value = self.grid[row_index][col_index]

                # If cell_value is 15, it is a special area or normal wall
                # is_special = cell_value == 15
                # token = self.special_token if is_special else self.wall_token
                if cell_value == 15:
                    token = self.special_token
                else:
                    token = self.wall_token
                self._draw_cell_walls(
                    canvas,
                    row_index,
                    col_index,
                    cell_value,
                    token,
                )

        # Draw the solution path using 2x2 blocks
        pt = self.path_token
        for point_index, (point_x, point_y) in enumerate(path_points):
            if 0 <= point_x < grid_width and 0 <= point_y < grid_height:
                # Calculate the top-left corner of the 2x2 path area
                path_row_start = point_y * 3 + 1
                path_col_start = point_x * 3 + 1
                self._fill(
                    canvas, path_row_start, path_col_start, 2, 2, pt
                )

                # Connect current path point to the next point to avoid gaps
                if point_index + 1 < len(path_points):
                    next_x, next_y = path_points[point_index + 1]

                    # Fill the bridge vertically if moving between rows
                    if next_x == point_x:
                        step = 2 if next_y > point_y else -1
                        link_row = path_row_start + step
                        self._fill(canvas, link_row, path_col_start, 1, 2, pt)

                    # Fill the bridge horizontally if moving between columns
                    elif next_y == point_y:
                        step = 2 if next_x > point_x else -1
                        link_col = path_col_start + step
                        self._fill(canvas, path_row_start, link_col, 2, 1, pt)

        # Place Entry and Exit markers in the middle of their cells
        if entry_point:
            entry_x, entry_y = entry_point
            entry_row_start = entry_y * 3 + 1
            entry_col_start = entry_x * 3 + 1
            self._fill(
                canvas, entry_row_start, entry_col_start, 2, 2,
                self.entry_token,
            )
        if exit_point:
            exit_x, exit_y = exit_point
            exit_row_start = exit_y * 3 + 1
            exit_col_start = exit_x * 3 + 1
            self._fill(
                canvas, exit_row_start, exit_col_start, 2, 2, self.exit_token
            )

        # Print each row of the canvas to the terminal
        for row in canvas:
            print("".join(row))

    def _fill(self, canvas, start_row, start_col, row_count, col_count, token):
        """Fill a specific rectangle on the canvas with a chosen token"""
        for row_offset in range(row_count):
            for col_offset in range(col_count):
                current_row = start_row + row_offset
                current_col = start_col + col_offset
                # Verify that coordinates are inside the canvas
                in_row = 0 <= current_row < len(canvas)
                in_col = 0 <= current_col < len(canvas[0])
                if in_row and in_col:
                    # do not paint over special tokens
                    if canvas[current_row][current_col] != self.special_token:
                        canvas[current_row][current_col] = token

    def _draw_cell_walls(self, canvas, row_index,
                         col_index, cell_value, token) -> None:
        """Draw the boundaries of a cell based on its bitwise value."""
        row_start = row_index * 3
        col_start = col_index * 3

        # North wall
        if cell_value & 1:
            self._fill(canvas, row_start, col_start, 1, 4, token)
        # South wall
        if cell_value & 4:
            self._fill(canvas, row_start + 3, col_start, 1, 4, token)
        # West wall
        if cell_value & 8:
            self._fill(canvas, row_start, col_start, 4, 1, token)
        # East wall
        if cell_value & 2:
            self._fill(canvas, row_start, col_start + 3, 4, 1, token)
