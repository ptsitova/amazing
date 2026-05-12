# ANSIANSI escape codes for terminal commands
# \033[41m   Sets the background color to RED
# \033 esc octal code, [ separetor for command

class MazeRenderer:
    def __init__(
        self,
        grid: list[list[int]],
        wall_token: str,
        special_token: str = "\033[47m  \033[0m",
        path_token: str = "\033[41m  \033[0m",
        entry_token: str = "\033[41m\033[97mEE\033[0m",
        exit_token: str = "\033[41m\033[97mXX\033[0m",
    ) -> None:
        self.grid = grid
        self.reset = "\033[0m"
        self.wall_token = wall_token
        self.special_token = special_token
        self.path_token = path_token
        self.entry_token = entry_token
        self.exit_token = exit_token

    def render(
        self,
        entry_point: tuple[int, int],
        exit_point: tuple[int, int],
        path_points: list[tuple[int, int]],
    ) -> None:
        grid_height, grid_width = len(self.grid), len(self.grid[0])
        canvas = [
            ["  " for _ in range(grid_width * 2 + 1)]
            for _ in range(grid_height * 2 + 1)
        ]

        # for each row in maze
        for row_index in range(grid_height):
            for col_index in range(grid_width):
                cell_value = self.grid[row_index][col_index]

                # Special cell check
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

        # Drawing path
        for point_index, (point_x, point_y) in enumerate(path_points):
            if 0 <= point_x < grid_width and 0 <= point_y < grid_height:
                canvas[point_y * 2 + 1][point_x * 2 + 1] = self.path_token
                if point_index + 1 < len(path_points):
                    next_x, next_y = path_points[point_index + 1]
                    link_row = point_y * 2 + 1 + (next_y - point_y)
                    link_col = point_x * 2 + 1 + (next_x - point_x)
                    if (
                        0 <= link_row < len(canvas)
                        and 0 <= link_col < len(canvas[0])
                    ):
                        canvas[link_row][link_col] = self.path_token

        # Entry/Exit
        if (
            entry_point
            and 0 <= entry_point[0] < grid_width
            and 0 <= entry_point[1] < grid_height
        ):
            canvas[
                entry_point[1] * 2 + 1
            ][entry_point[0] * 2 + 1] = self.entry_token
        if (
            exit_point
            and 0 <= exit_point[0] < grid_width
            and 0 <= exit_point[1] < grid_height
        ):
            canvas[
                exit_point[1] * 2 + 1
            ][exit_point[0] * 2 + 1] = self.exit_token

        for row in canvas:
            print("".join(row))

    def _fill(
        self,
        canvas: list[list[str]],
        start_row: int,
        start_col: int,
        row_count: int,
        col_count: int,
        token: str,
    ) -> None:
        for row_offset in range(row_count):
            for col_offset in range(col_count):
                current_row = start_row + row_offset
                current_col = start_col + col_offset

                if (
                    current_row < len(canvas)
                    and current_col < len(canvas[0])
                ):
                    if canvas[current_row][current_col] != self.special_token:
                        canvas[current_row][current_col] = token

    def _draw_cell_walls(
        self,
        canvas: list[list[str]],
        row_index: int,
        col_index: int,
        cell_value: int,
        token: str,
    ) -> None:
        """Draw all visible walls for one maze cell"""
        if cell_value & 1:
            self._fill(canvas, row_index * 2, col_index * 2, 1, 3, token)
        if cell_value & 4:
            self._fill(canvas, row_index * 2 + 2, col_index * 2, 1, 3, token)
        if cell_value & 8:
            self._fill(canvas, row_index * 2, col_index * 2, 3, 1, token)
        if cell_value & 2:
            self._fill(canvas, row_index * 2, col_index * 2 + 2, 3, 1, token)
