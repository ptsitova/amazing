from backend.config_parser import parse_config_file, Config
from pathlib import Path


class MazeGenerator:
    def __init__(self,
                 config_file: Path) -> None:
        config_data: Config = parse_config_file(config_file)
        self.width = config_data.width
        self.height = config_data.height
        self.entry = config_data.entry
        self.exit = config_data.exit
        self.output_file = config_data.output_file
        self.perfect = config_data.perfect
        self.seed = config_data.seed
        self.maze = self._initialize_maze()

    def _initialize_maze(self):
        """Initialize the maze grid with default wall configurations."""
        # Create a grid (list of lists) where each cell is represented by a hex number.
        # Initially, all walls are closed (represented by 0xF, binary 1111).
        return [[0xF for _ in range(self.width)] for _ in range(self.height)]

    def generate(self):
        """Generate the maze using a specific algorithm."""
        pass

    def has_north_wall(self, x: int, y: int) -> bool:
        """Check if the north wall of the cell at (x, y) is closed."""
        return bool(self.maze[y][x] & 0x1)

    def has_east_wall(self, x: int, y: int) -> bool:
        """Check if the east wall of the cell at (x, y) is closed."""
        return bool(self.maze[y][x] & 0x2)

    def has_south_wall(self, x: int, y: int) -> bool:
        """Check if the south wall of the cell at (x, y) is closed."""
        return bool(self.maze[y][x] & 0x4)

    def has_west_wall(self, x: int, y: int) -> bool:
        """Check if the west wall of the cell at (x, y) is closed."""
        return bool(self.maze[y][x] & 0x8)

    def set_north_wall(self, x: int, y: int, closed: bool):
        """Set the north wall of the cell at (x, y) to closed or open."""
        if closed:
            self.maze[y][x] |= 0x1
        else:
            self.maze[y][x] &= ~0x1

    def set_east_wall(self, x: int, y: int, closed: bool):
        """Set the east wall of the cell at (x, y) to closed or open."""
        if closed:
            self.maze[y][x] |= 0x2
        else:
            self.maze[y][x] &= ~0x2

    def set_south_wall(self, x: int, y: int, closed: bool):
        """Set the south wall of the cell at (x, y) to closed or open."""
        if closed:
            self.maze[y][x] |= 0x4
        else:
            self.maze[y][x] &= ~0x4

    def set_west_wall(self, x: int, y: int, closed: bool):
        """Set the west wall of the cell at (x, y) to closed or open."""
        if closed:
            self.maze[y][x] |= 0x8
        else:
            self.maze[y][x] &= ~0x8

    def print_maze(self):
        """Print the maze in ASCII format for visualization."""
        for y in range(self.height):
            # Print the top walls
            for x in range(self.width):
                print("+---" if self.has_north_wall(x, y) else "+  ", end="")
            print("+")

            # Print the middle (left walls and spaces)
            for x in range(self.width):
                print("|   " if self.has_west_wall(x, y) else "    ", end="")
            print("|")

        # Print the bottom walls
        for x in range(self.width):
            print("+---" if self.has_south_wall(x, self.height - 1) else "+  ", end="")
        print("+")

    def save_to_file(self,
                     filename: str) -> None:
        """Save the maze to a file in the specified format."""
        pass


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
