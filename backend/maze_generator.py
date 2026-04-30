import random
from backend.config_parser import parse_config_file, Config
from pathlib import Path
from typing import Literal


class MazeError(Exception):
    pass


class MazeGenerator:
    def __init__(self,
                 config_file: Path) -> None:
        config_data: Config = parse_config_file(config_file)
        self.width: int = config_data.width
        self.height: int = config_data.height
        self.entry: tuple[int, int] = config_data.entry
        self.exit: tuple[int, int] = config_data.exit
        self.output_file: str = config_data.output_file
        self.perfect: bool = config_data.perfect
        self.seed: int = config_data.seed
        self.logo: set[tuple[int, int]] = self._generate_logo()
        self.initial_maze = self._initialize_maze()
        self._generate()

    def _generate_logo(self) -> set[tuple[int, int]]:
        """Checks if the maze is suitable for the logo, calculates position.

        Returns:
            set[tuple[int, int]]: set of cells that form the 42 logo.
        """
        MIN_WIDTH:      Literal[11] = 11
        MIN_HEIGHT:     Literal[9] = 9
        logo_position:  set[tuple[int, int]] = set()
        logo_cells:     set[tuple[int, int]]
        center_x:       int = (self.width // 2) - 4
        center_y:       int = (self.height // 2) - 3

        try:
            if self.width < MIN_WIDTH or self.height < MIN_HEIGHT:
                raise MazeError(f"Maze size ({self.width} x {self.height}) " +
                                "does not allow to place the 42 logo inside.")
        except MazeError as e:
            print(f"ERROR: {e} Minimum size is {MIN_WIDTH}x{MIN_HEIGHT}.")
            return logo_position

        logo_cells = [
                                    (3, 0),             (6, 0), (7, 0),       
                            (2, 1), (3, 1),     (5, 1),                 (8, 1),
                    (1, 2),         (3, 2),                             (8, 2),
            (0, 3),                 (3, 3),                     (7, 3),
            (0, 4), (1, 4), (2, 4), (3, 4),             (6, 4),
                                    (3, 5),     (5, 5),
                                    (3, 6),     (5, 6), (6, 6), (7, 6), (8, 6)
        ]

        for logo_x, logo_y in logo_cells:
            x = center_x + logo_x
            y = center_y + logo_y
            logo_position.add((x, y))

        return logo_position


    def _initialize_maze(self) -> list[list[int]]:
        """Initialize the maze grid with default wall configurations."""
        # Create a grid (list of lists) where each cell is represented by a hex number.
        # Initially, all walls are closed (represented by binary 1111, hex 0xF).
        return [[0b1111 for _ in range(self.width)] for _ in range(self.height)]

    def _generate(self):
        """Generate the maze using Recursive Backtracker algorithm or Depth-first search."""
        x, y = self.entry
        building_path = [(x, y)]
        visited: set[tuple[int, int]] = set()
        visited.add((x, y))

        while building_path:
            x, y = building_path[-1] # check the top of the stack
            neighbours = self._find_unvisited_neighbours(x, y, visited)
            if neighbours:
                new_x, new_y = random.choice(neighbours)
                self.remove_wall_between(x, y, new_x, new_y)
                visited.add((new_x, new_y))
                building_path.append((new_x, new_y))
                break # move to a new cell
            else:
                building_path.pop() # no unvisited neighbours >>> walk back

    def _find_unvisited_neighbours(self,
                                   x: int,
                                   y: int,
                                   visited: set) -> list:
        """Finds and returns (as a list) all the adjacent cells with closed walls"""
        neighbours: list = []
        directions: list[tuple[str, int, int]] = [
                ("north", 0, -1),
                ("east", 1, 0),
                ("south", 0, 1),
                ("west", -1, 0),
            ]
        random.shuffle(directions) # method for shuffling list, no new list being created

        for direction, direction_x, direction_y in directions:
            new_x = x + direction_x
            new_y = y + direction_y
            if (new_x < 0 or new_x >= self.width or
                new_y < 0 or new_y >= self.height or
                (new_x, new_y)in visited):
                continue # skip this cell
        

    # def has_north_wall(self, x: int, y: int) -> bool:
    #     """Check if the north wall of the cell at (x, y) is closed."""
    #     return bool(self.maze[y][x] & 0x1)

    # def has_east_wall(self, x: int, y: int) -> bool:
    #     """Check if the east wall of the cell at (x, y) is closed."""
    #     return bool(self.maze[y][x] & 0x2)

    # def has_south_wall(self, x: int, y: int) -> bool:
    #     """Check if the south wall of the cell at (x, y) is closed."""
    #     return bool(self.maze[y][x] & 0x4)

    # def has_west_wall(self, x: int, y: int) -> bool:
    #     """Check if the west wall of the cell at (x, y) is closed."""
    #     return bool(self.maze[y][x] & 0x8)

    # def set_north_wall(self, x: int, y: int, closed: bool):
    #     """Set the north wall of the cell at (x, y) to closed or open."""
    #     if closed:
    #         self.maze[y][x] |= 0x1
    #     else:
    #         self.maze[y][x] &= ~0x1

    # def set_east_wall(self, x: int, y: int, closed: bool):
    #     """Set the east wall of the cell at (x, y) to closed or open."""
    #     if closed:
    #         self.maze[y][x] |= 0x2
    #     else:
    #         self.maze[y][x] &= ~0x2

    # def set_south_wall(self, x: int, y: int, closed: bool):
    #     """Set the south wall of the cell at (x, y) to closed or open."""
    #     if closed:
    #         self.maze[y][x] |= 0x4
    #     else:
    #         self.maze[y][x] &= ~0x4

    # def set_west_wall(self, x: int, y: int, closed: bool):
    #     """Set the west wall of the cell at (x, y) to closed or open."""
    #     if closed:
    #         self.maze[y][x] |= 0x8
    #     else:
    #         self.maze[y][x] &= ~0x8

    # def print_maze(self):
    #     """Print the maze in ASCII format for visualization."""
    #     for y in range(self.height):
    #         # Print the top walls
    #         for x in range(self.width):
    #             print("+---" if self.has_north_wall(x, y) else "+  ", end="")
    #         print("+")

    #         # Print the middle (left walls and spaces)
    #         for x in range(self.width):
    #             print("|   " if self.has_west_wall(x, y) else "    ", end="")
    #         print("|")

    #     # Print the bottom walls
    #     for x in range(self.width):
    #         print("+---" if self.has_south_wall(x, self.height - 1) else "+  ", end="")
    #     print("+")

    # def save_to_file(self,
    #                  filename: str) -> None:
    #     """Save the maze to a file in the specified format."""
    #     pass


# def draw_maze(maze):
#     for y in range(len(maze)):
#         top_line = '*'
#         for x in range(len(maze[y])):
#             top, _, _, _ = cell_to_ascii(maze[y][x])
#             top_line += top
#         print(top_line)

#         middle_line = ''
#         for x in range(len(maze[y])):
#             _, right, _, left = cell_to_ascii(maze[y][x])
#             middle_line += left + '   '
#         middle_line += right
#         print(middle_line)

#     bottom_line = '*'
#     for x in range(len(maze[0])):
#         _, _, bottom, _ = cell_to_ascii(maze[-1][x])
#         bottom_line += bottom
#     print(bottom_line)


# class Cell:
#     def __init__(self):
#         self.north = True
#         self.east = True
#         self.south = True
#         self.west = True


# def cell_to_ascii(cell):
#     top = '---*' if cell.north else '   *'
#     right = '|' if cell.east else ' '
#     bottom = '---*' if cell.south else '   *'
#     left = '|' if cell.west else ' '

#     return top, right, bottom, left


# # Example usage
# width, height = 15, 15
# maze = [[Cell() for _ in range(width)] for _ in range(height)]
# draw_maze(maze)


if __name__ == "__main__":
    parse_config_file(Path("../config.txt"), debug=True)
