# ANSI escape codes for terminal commands
# \033[41m sets the background color to RED
# \033 is the escape code, [ is the separator for the command
class MazeRenderer:
    CELL_SIZE = 3
    PATH_CELL_SIZE = 2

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

    def _make_canvas(
        self, canvas_height: int, canvas_width: int
    ) -> list[list[str]]:
        """Creates an empty canvas"""
        return [["  " for _ in range(canvas_width)]
                for _ in range(canvas_height)]

    # take from "logic grid" coords and number(mask)
    def _read_data_walls(self, canvas: list[list[str]]) -> None:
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

    def _draw_path(
        self,
        canvas: list[list[str]],
        path_points: list[tuple[int, int]],
    ) -> None:
        """Draw the precomputed path cells and the corridor between them"""
        if not path_points:
            return

        for current_cell, next_cell in zip(path_points, path_points[1:]):
            current_x, current_y = current_cell
            next_x, next_y = next_cell
            # drow 2x2 cell path in a current cell
            self._draw_path_cell(canvas, current_x, current_y)
            # draw 1 px beetween next path cell
            self._draw_path_bridge(canvas, current_x, current_y,
                                   next_x, next_y)
        # draw the final cell that was never current in the loop
        # bc one list in zep shorter [1:]
        last_x, last_y = path_points[-1]
        self._draw_path_cell(canvas, last_x, last_y)

    def _draw_path_cell(
        self, canvas: list[list[str]], cell_x: int, cell_y: int
    ) -> None:
        # get coords of first pixel inner path cell
        # were we finaly have to make somo colors!
        cell_inner_top, cell_inner_left = self._cell_inner_origin(
            cell_x,
            cell_y,
        )
        self._fill(canvas, cell_inner_top, cell_inner_left,
                   height=self.PATH_CELL_SIZE, width=self.PATH_CELL_SIZE,
                   draw_token=self.path_token)

    def _draw_path_bridge(
        self,
        canvas: list[list[str]],
        cell_x: int,
        cell_y: int,
        next_x: int,
        next_y: int,
    ) -> None:
        # get the top-left pixel of the current cell interior
        cell_inner_top, cell_inner_left = self._cell_inner_origin(
            cell_x,
            cell_y,
        )

        if next_x == cell_x:  # -------------------moving vertically
            if next_y > cell_y:
                bridge_row = cell_inner_top + 2  # next cell is below
            else:
                bridge_row = cell_inner_top - 1  # next cell is above
            # 1 row, 2 cols — horizontal strip bridging the wall
            self._fill(canvas, bridge_row, cell_inner_left,
                       height=1, width=2, draw_token=self.path_token)

        elif next_y == cell_y:  # ---------------moving horizontally
            if next_x > cell_x:
                bridge_col = cell_inner_left + 2  # next cell is to the right
            else:
                bridge_col = cell_inner_left - 1  # next cell is to the right
            # 2 rows, 1 col — vertical strip bridging the wall
            self._fill(canvas, cell_inner_top, bridge_col,
                       height=2, width=1, draw_token=self.path_token)

    def _cell_inner_origin(self, cell_x: int, cell_y: int) -> tuple[int, int]:
        """Return the top-left pixel of the inside of a maze cell
        one step from the wall"""
        return cell_y * self.CELL_SIZE + 1, cell_x * self.CELL_SIZE + 1

    def _draw_marker(
        self,
        canvas: list[list[str]],
        cell_point: tuple[int, int],
        token: str,
    ) -> None:
        """Draws an entry or exit marker at the center of a cell"""
        marker_x, marker_y = cell_point
        self._fill(canvas,
                   marker_y * self.CELL_SIZE + 1,
                   marker_x * self.CELL_SIZE + 1,
                   self.PATH_CELL_SIZE, self.PATH_CELL_SIZE, token)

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

        canvas_big = self._make_canvas(canvas_height, canvas_width)
        # here we pass the scaled canvas
        self._read_data_walls(canvas_big)
        self._draw_path(canvas_big, path_points)
        self._draw_marker(canvas_big, entry_point, self.entry_token)
        self._draw_marker(canvas_big, exit_point,  self.exit_token)

        for row in canvas_big:
            print("".join(row))

    # -------------------------------------------------------------------------

    def _fill(
        self,
        canvas: list[list[str]],
        row_y: int,
        col_x: int,
        height: int,
        width: int,
        draw_token: str,
    ) -> None:
        """
        Paints a rectangle on the canvas with the given token.
        (row, col) is the top-left corner of the rectangle.
        """

        for y in range(height):
            for x in range(width):
                canvas_row = row_y + y
                canvas_col = col_x + x
                # colors happend HERE!
                if canvas[canvas_row][canvas_col] != self.token_42:
                    canvas[canvas_row][canvas_col] = draw_token

        # coords  grid_x, grid_y
    def _draw_cell_walls(
        self,
        canvas: list[list[str]],
        grid_x: int,
        grid_y: int,
        wall_mask: int,
        wall_color: str,
    ) -> None:
        """
        Draws the walls of a single cell using a bitmask.
        Each cell occupies a 3x3 pixel block on the canvas.
        Cell layout on canvas (W = wall pixel, . = interior):
          col: 0  1  2  3
        row 0: [W][W][W][W]  <- north wall
        row 1: [W][.][.][W]
        row 2: [W][.][.][W]
        row 3: [W][W][W][W]  <- south wall
               ^           ^
             west         east
        """
        # Here we have coord of cell in new canvas
        cell_start_x = grid_x * self.CELL_SIZE
        cell_start_y = grid_y * self.CELL_SIZE

        # teke top of cell and make 3 steps down
        cell_edge_right = cell_start_x + self.CELL_SIZE
        cell_edge_bottom = cell_start_y + self.CELL_SIZE

        # A wall spans CELL_SIZE + 1 pixels (pixels 0, 1, 2, 3 inclusive)
        wall_size = self.CELL_SIZE + 1
        if wall_mask & 1:  # north
            self._fill(canvas, cell_start_x,
                       cell_start_y, 1, wall_size, wall_color)
        if wall_mask & 4:  # south
            self._fill(canvas, cell_edge_right,
                       cell_start_y, 1, wall_size, wall_color)
        if wall_mask & 8:  # west
            self._fill(canvas, cell_start_x,
                       cell_start_y, wall_size, 1, wall_color)
        if wall_mask & 2:  # east
            self._fill(canvas, cell_start_x, cell_edge_bottom,
                       wall_size, 1, wall_color)
