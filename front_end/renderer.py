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
        self.grid = grid
        self.wall_color = wall_color
        self.token_42 = token_42
        self.path_token = path_token
        self.entry_token = entry_token
        self.exit_token = exit_token
        self.width_grid = len(grid)
        self.height_grid = len(grid[0])

    # -------------------------------------------------------------------------

    def _make_canvas(self, canvas_height, canvas_width):
        """Creates an empty canvas
        each str is pxl """
        canvas = []
        for _ in range(canvas_height):
            row = []
            for _ in range(canvas_width):
                row.append("  ")
            canvas.append(row)
        return canvas

    def _read_data_walls(self, canvas):
        """Draws walls for every cell in the grid using bitmasks"""
        for cell_x in range(self.width_grid):
            for cell_y in range(self.height_grid):
                wall_mask = self.grid[cell_x][cell_y]
                if wall_mask == 15:
                    wall_color = self.token_42
                else:
                    wall_color = self.wall_color
                    # coords of cell and value (mask)
                self._draw_cell_walls(canvas, cell_x,
                                      cell_y, wall_mask, wall_color)

    def _draw_path(self, canvas, path_points):
        """Draws path points and bridge segments between consecutive points."""
        for point_index, (cell_col, cell_row) in enumerate(path_points):
            col_in_bounds = 0 <= cell_col < self.height_grid
            row_in_bounds = 0 <= cell_row < self.width_grid
            if not col_in_bounds or not row_in_bounds:
                continue

            # Cell interior starts at offset +1 from the cell corner (corner = wall)
            cell_inner_top = cell_row * 3 + 1
            cell_inner_left = cell_col * 3 + 1
            self._fill(canvas, cell_inner_top, cell_inner_left,
                       height=2, width=2, draw_token=self.path_token)

            # Draw a bridge to the next point to avoid gaps between path cells
            if point_index + 1 < len(path_points):
                next_col, next_row = path_points[point_index + 1]

                if next_col == cell_col:  # moving vertically
                    if next_row > cell_row:
                        bridge_row = cell_inner_top + 2
                    else:
                        bridge_row = cell_inner_top - 1
                    self._fill(canvas, bridge_row, cell_inner_left,
                               height=1, width=2, draw_token=self.path_token)

                elif next_row == cell_row:  # moving horizontally
                    if next_col > cell_col:
                        bridge_col = cell_inner_left + 2
                    else:
                        bridge_col = cell_inner_left - 1
                    self._fill(canvas, cell_inner_top, bridge_col,
                               height=2, width=1, draw_token=self.path_token)

    def _draw_marker(self, canvas, point, token):
        """Draws an entry or exit marker at the center of a cell."""
        if point is None:
            return
        marker_col, marker_row = point
        self._fill(canvas,
                   row=marker_row * 3 + 1,
                   col=marker_col * 3 + 1,
                   height=2, width=2, draw_token=token)

    # -------------------------------------------------------------------------

    def render(
        self,
        entry_point: tuple[int, int],
        exit_point: tuple[int, int],
        path_points: list[tuple[int, int]],
    ) -> None:
        # Each cell occupies 3x3 pixels on the canvas + 1 shared border
        # on each ends
        canvas_height = self.width_grid * 3 + 1
        canvas_width = self.height_grid * 3 + 1

        canvas = self._make_canvas(canvas_height, canvas_width)
        # here we pass the scaled canvas
        self._read_data_walls(canvas)
        self._draw_path(canvas, path_points)
        self._draw_marker(canvas, entry_point, self.entry_token)
        self._draw_marker(canvas, exit_point,  self.exit_token)

        for row in canvas:
            print("".join(row))

    # -------------------------------------------------------------------------

    def _fill(self, canvas, row, col, height, width, draw_token):
        """
        Paints a rectangle on the canvas with the given token.
        (row, col) is the top-left corner of the rectangle.
        """
        canvas_height = len(canvas)
        canvas_width = len(canvas[0])

        for row_offset in range(height):
            for col_offset in range(width):
                canvas_row = row + row_offset
                canvas_col = col + col_offset

                row_in_bounds = 0 <= canvas_row < canvas_height
                col_in_bounds = 0 <= canvas_col < canvas_width
                if not row_in_bounds or not col_in_bounds:
                    continue

                # Do not paint over special tokens
                if canvas[canvas_row][canvas_col] != self.token_42:
                    canvas[canvas_row][canvas_col] = draw_token

        # coords  grid_x, grid_y
    def _draw_cell_walls(self, canvas, grid_x, grid_y, wall_mask, wall_color):
        """
        Draws the walls of a single cell using a bitmask.

        Each cell occupies a 3x3 pixel block on the canvas.
        Walls are drawn along the edges of that block (pixel 0 and pixel 3)
        The cell interior is pixels 1-2 in both row and column.

        Cell layout on canvas (W = wall pixel, . = interior):
          col: 0  1  2  3
        row 0: [W][W][W][W]  <- north wall
        row 1: [W][.][.][W]
        row 2: [W][.][.][W]
        row 3: [W][W][W][W]  <- south wall
               ^           ^
             west         east
        """
        CELL_SIZE = 3  # one cell = 3 pixels. walls sit at pixel 0 and pixel 3

        # Here we have coord of cell in new canvas
        cell_start_x = grid_x * CELL_SIZE
        cell_start_y = grid_y * CELL_SIZE

        # Pixel edges of the cell block cell_edge_top
        # cell_edge_top = cell_start_x
        cell_edge_bottom = cell_start_x + CELL_SIZE
        # cell_start_y = cell_start_y
        cell_edge_right = cell_start_y + CELL_SIZE

        # A wall spans CELL_SIZE + 1 pixels (pixels 0, 1, 2, 3 inclusive)
        wall_size = CELL_SIZE + 1

        if wall_mask & 1:  # north
            self._fill(canvas, cell_start_x, cell_start_y,
                       height=1, width=wall_size, draw_token=wall_color)
        if wall_mask & 4:  # south
            self._fill(canvas, cell_edge_bottom, cell_start_y,
                       height=1, width=wall_size, draw_token=wall_color)
        if wall_mask & 8:  # west
            self._fill(canvas, cell_start_x, cell_start_y,
                       height=wall_size, width=1, draw_token=wall_color)
        if wall_mask & 2:  # east
            self._fill(canvas, cell_start_x, cell_edge_right,
                       height=wall_size, width=1, draw_token=wall_color)
