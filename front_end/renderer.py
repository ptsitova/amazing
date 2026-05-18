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
        # self.grid[vert_pos][horz_pos]
        for row_index in range(grid_height):
            for col_index in range(grid_width):
                cell_value = self.grid[row_index][col_index]

                if cell_value == 15:
                    draw_token = self.special_token
                else:
                    draw_token = self.wall_token
                    # we have color here and pass cell_value for bit mask
                self._draw_cell_walls(canvas, row_index, col_index,
                                      cell_value, draw_token)

        # Instead of writing self.path_token (lines 60, 71, 75)
        pt = self.path_token
        for point_index, (point_x, point_y) in enumerate(path_points):
            x_in_bounds = 0 <= point_x < grid_width
            y_in_bounds = 0 <= point_y < grid_height
            if x_in_bounds and y_in_bounds:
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
            self._fill(canvas, exit_row_start,
                       exit_col_start, 2, 2, self.exit_token)

        # Print each row of the canvas to the terminal
        for row in canvas:
            print("".join(row))

    def _fill(self, canvas, start_row, start_col, height, width,
              draw_token):
        # here we have a double loop iterates over all coordinates
        # inside a rectngl cells/walls found their positions on the canvas
        # and paints them
        for row_index in range(height):
            for col_index in range(width):
                current_row = start_row + row_index
                current_col = start_col + col_index
                rows, cols = len(canvas), len(canvas[0])
                # skip coordinates outside the canvas
                if not (0 <= current_row < rows and 0 <= current_col < cols):
                    continue
                # do not paint over special tokens
                if canvas[current_row][current_col] != self.special_token:
                    canvas[current_row][current_col] = draw_token

    # canvas, cell position (row_index, col_index), wall bitmask (cell_value)
    #  and what to draw with (draw_token)
    def _draw_cell_walls(self, canvas, row_index,
                         col_index, cell_value, draw_token) -> None:
        """first step:
        row_start = 0 * 3 = 0
        col_start = 0 * 3 = 0
        """
        cell_size = 3
        wall_len = cell_size + 1
        # size of one cell is 3, so I multiply the index by cell 3 to get the
        # coordinate of its origin on the canvas
        row_start = row_index * cell_size
        col_start = col_index * cell_size
        top_row = row_start  # -----------------top boundary of the cell
        bottom_row = row_start + cell_size  # --bottom boundary
        left_col = col_start  # ----------------left boundary of the cell
        right_col = col_start + cell_size  # ---right boundary

        # row 0: [■][■][■][■]      ■ = wall_token
        # row 1: [■][ ][ ][■]     [ ] = empty
        # row 2: [■][ ][ ][■]
        # row 3: [■][■][■][■]
        #  # North wall
        if cell_value & 1:
            self._fill(canvas, top_row, left_col, 1, wall_len, draw_token)
        # South wall
        if cell_value & 4:
            self._fill(canvas, bottom_row, left_col, 1, wall_len, draw_token)
        # West wall
        if cell_value & 8:
            self._fill(canvas, top_row, left_col, wall_len, 1, draw_token)
        # East wall
        if cell_value & 2:
            self._fill(canvas, top_row, right_col, wall_len, 1, draw_token)
