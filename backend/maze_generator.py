import random
from backend.config_parser import parse_config_file, Config
from pathlib import Path
from collections import deque


class MazeError(Exception):
    pass


class MazeGenerator:
    def __init__(self,
                 config_file: Path) -> None:
        config_data: Config =               parse_config_file(config_file)
        self.width: int =                   config_data.width
        self.height: int =                  config_data.height
        self.entry: tuple[int, int] =       config_data.entry
        self.exit: tuple[int, int] =        config_data.exit
        self.output_file: str =             config_data.output_file
        self.perfect: bool =                config_data.perfect
        self.seed: int =                    config_data.seed
        random.seed(self.seed) # initializes Python’s random method with custom seed
        self.logo: set[tuple[int, int]] =   self._generate_logo()
        self.maze: list[list[int]] =        self._initialize_maze()
        self.shortest_path: list[tuple[int, int]] = list()
        self._generate()

    def _generate_logo(self) -> set[tuple[int, int]]:
        """Checks if the maze is suitable for the logo, calculates position.

        Returns:
            set[tuple[int, int]]: set of cells that form the 42 logo.
        """
        MIN_WIDTH: int =                        11
        MIN_HEIGHT: int =                       9
        logo_position: set[tuple[int, int]] =   set()
        logo_cells: list[tuple[int, int]]
        center_x: int =                         (self.width // 2) - 4
        center_y: int =                         (self.height // 2) - 3

        if self.width < MIN_WIDTH or self.height < MIN_HEIGHT:
            print(f"ERROR: Maze size ({self.width} x {self.height})" +
                "does not allow to place the 42 logo inside." +
                f" Minimum size is {MIN_WIDTH}x{MIN_HEIGHT}.")
            return logo_position

        logo_cells = [
                                    (3, 0),             (6, 0), (7, 0),       
                            (2, 1), (3, 1),     (5, 1),                 (8, 1),
                    (1, 2),         (3, 2),                             (8, 2),
            (0, 3),                                             (7, 3),
            (0, 4), (1, 4), (2, 4), (3, 4),             (6, 4),
                                    (3, 5),     (5, 5),
                                    (3, 6),     (5, 6), (6, 6), (7, 6), (8, 6)
        ]

        for logo_x, logo_y in logo_cells:
            x = center_x + logo_x
            y = center_y + logo_y
            logo_position.add((x, y))

        if self.entry in logo_position:
            print(f"Maze entry point {self.entry} is inside of the 42 logo")
            raise MazeError("Coludn't generate a maze")
        if self.exit in logo_position:
            print(f"Maze exit point {self.exit} is inside of the 42 logo")
            exit()

        return logo_position

    def _initialize_maze(self) -> list[list[int]]:
        """Initialize the maze grid with default wall configurations."""
        # Create a grid (list of lists) where each cell is represented by a hex number.
        # Initially, all walls are closed (represented by binary 1111, hex 0xF).
        # Returns a list of rows, where each row is a list of cells.
        # This is the most common way to represent a 2D grid in Python, 
        # and it explains why we use self.maze[y][x] instead of self.maze[x][y] further in code.
        return [[0b1111 for _ in range(self.width)] for _ in range(self.height)]

    def _generate(self):
        """Generate the maze using Recursive Backtracker algorithm or Depth-first search."""
        # print(f"Initialized maze: {self.maze}")
        x, y = self.entry
        building_path: list[tuple[int, int]] = [(x, y)]
        visited: set[tuple[int, int]] = {(x, y)}

        while building_path:
            x, y = building_path[-1] # check the top of the stack
            unvisited: list[tuple[int, int]] = self._unvisited_neighbours(x, y, visited)

            if unvisited:
                new_x, new_y = random.choice(unvisited)
                self._remove_wall_between(x, y, new_x, new_y)
                visited.add((new_x, new_y))
                building_path.append((new_x, new_y))

                # Save the shortest path if exit is reached
                if (new_x, new_y) == self.exit:
                    self.shortest_path = building_path.copy()

            else:
                building_path.pop() # no unvisited neighbours >>> walk back

        if not self.perfect:
            self._unperfect_the_maze()
            # -------------------------------Check for 3x3 or larger open areas
            while self._has_large_open_areas():
                self._unperfect_the_maze() # Go again
            self._imperfect_maze_solver()


    def _unvisited_neighbours(self,
                              x: int,
                              y: int,
                              visited: set) -> list[tuple[int, int]]:
        """Finds and returns (as a list) all the adjacent cells with closed walls between them and (x, y)."""
        neighbours: list[tuple[int, int]] = []
        directions: list[tuple[int, int, int]] = [
            (0, -1, 0b0001),    # north
            (1, 0, 0b0010),     # east
            (0, 1, 0b0100),     # south
            (-1, 0, 0b1000),    # west
            ]
        random.shuffle(directions) # method for shuffling list, no new list being created

        for direction_x, direction_y, wall_bit in directions:
            new_x = x + direction_x
            new_y = y + direction_y
            if (new_x < 0 or new_x >= self.width or
                new_y < 0 or new_y >= self.height or
                (new_x, new_y) in visited or
                (new_x, new_y) in self.logo):
                continue # skip this cell
            if self.maze[y][x] & wall_bit:
                neighbours.append((new_x, new_y))
        return neighbours

    def _remove_wall_between(self,
                             x: int,
                             y: int,
                             new_x: int,
                             new_y: int) -> None:
        """Removes a wall between two adjacent cells of the maze."""

        if new_y == y - 1:        # new cell is north of current cell
            self._open_wall(x, y, "North")
            self._open_wall(new_x, new_y, "South")

        elif new_x == x + 1:          # new cell is east of current cell
            self._open_wall(x, y, "East")
            self._open_wall(new_x, new_y, "West")

        elif new_y == y + 1:        # new cell is south of current cell
            self._open_wall(x, y, "South")
            self._open_wall(new_x, new_y, "North")

        elif new_x == x - 1:        # new cell is west of current cell
            self._open_wall(x, y, "West")
            self._open_wall(new_x, new_y, "East")

    def _open_wall(self,
                   x: int,
                   y: int,
                   direction: str) -> None:
        """Opens a specific wall of the cell."""
        NORTH: int = 0b0001
        EAST: int =  0b0010
        SOUTH: int = 0b0100
        WEST: int =  0b1000
        # print(f"Opening {direction} wall at ({x}, {y}): {self.maze[y][x]:04b} -> ", end="")
        if direction == "North":
            self.maze[y][x] &= ~NORTH

        elif direction == "East":
            self.maze[y][x] &= ~EAST

        elif direction == "South":
            self.maze[y][x] &= ~SOUTH

        elif direction == "West":
            self.maze[y][x] &= ~WEST

        else:
            raise ValueError(f"Invalid direction: '{direction}'. " +
                             "Must be one of: 'North', 'East', 'South', 'West'.")
        
        # print(f"{self.maze[y][x]:04b}")
        
    def _unperfect_the_maze(self) -> None:
        """Make all eligible dead-ends into straight corridors."""
        DEAD_END: dict[int, tuple[int, int]] = {
            0b1110: (0, +1),  # No North wall → Open South
            0b1101: (-1, 0),  # No East wall → Open West
            0b1011: (0, -1),  # No South wall → Open North
            0b0111: (+1, 0)   # No West wall → Open East
        }
        visited_dead_ends = set()

        for y in range(self.height):
            for x in range(self.width):

                if (x, y) in visited_dead_ends:
                    continue

                cell: int = self.maze[y][x]

                if cell not in DEAD_END or (x, y) in self.logo:
                    continue

                # Get the direction in which the wall should be removed
                dead_end_x, dead_end_y = DEAD_END[cell]
                new_x = x + dead_end_x
                new_y = y + dead_end_y

                # Validate the target cell is within the maze grid and not part of the logo
                if (0 <= new_x < self.width and 0 <= new_y < self.height and
                    (new_x, new_y) not in self.logo):
                    self._remove_wall_between(x, y, new_x, new_y)
                    visited_dead_ends.add((x, y))

    def _has_large_open_areas(self) -> bool:
        """Check if the maze has any 3x3 (or larger) fully open areas."""
        for y in range(self.height - 2):
            for x in range(self.width - 2):
                # Check if the current 3x3 block is fully open
                open_area: bool = True
                # For a given cell (x, y), the loop checks all 9 cells in maze
                for direction_y in range(3):
                    for direction_x in range(3):
                        new_x = x + direction_x
                        new_y = y + direction_y

                        if (new_x, new_y) in self.logo:
                            open_area = False
                            break # Skip logo cells

                        if self.maze[new_y][new_x] != 0b0000:
                            open_area = False
                            break # Check if the cell has any walls
                    if not open_area:
                        break
                if open_area:
                    return open_area
        return open_area

    def _imperfect_maze_solver(self) -> None:
        """Find the shortest path from entry to exit using BFS - Breadth-First Search."""
        directions: list[tuple[int, int, int]] = [
            (0, -1, 0b0001),    # north x, y & wall bit for the north wall
            (1, 0, 0b0010),     # east x, y & wall bit for the east wall
            (0, 1, 0b0100),     # south x, y & wall bit
            (-1, 0, 0b1000),    # west  x, y & wall bit
            ]

        # Queue for BFS: stores (x, y, path), something like doubly linked list
        queue: deque[tuple[int, int, list[tuple[int, int]]]] = deque()
        queue.append((self.entry[0], self.entry[1], [self.entry]))
        visited: set[tuple[int, int]] = set()
        visited.add(self.entry)

        while queue:
            x, y, path = queue.popleft()

            if (x, y) == self.exit: # Check for Exit cell is reached
                self.shortest_path = path  # Store the shortest path
                break

            # Loops through every direction in every cell to find a way
            for direction_x, direction_y, wall_bit in directions:
                # Move only if there is no wall, checked via bit operation &
                if not self.maze[y][x] & wall_bit:
                    new_x = x + direction_x
                    new_y = y + direction_y
                    # Outside the maze grid check
                    if not (0 <= x < self.width and 0 <= y < self.height):
                        continue # skip this cell
                    if ((new_x, new_y) in visited or
                        (new_x, new_y) in self.logo):
                        continue # skip this cell
                    visited.add((new_x, new_y))
                    queue.append((new_x, new_y, path + [(new_x, new_y)]))


if __name__ == "__main__":
    parse_config_file(Path("../config.txt"), debug=True)















