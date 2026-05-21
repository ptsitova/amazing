from pathlib import Path
from collections import deque


def read_maze_file(file_path: Path) -> tuple[list[list[int]],
                                             tuple[int, int],
                                             tuple[int, int],
                                             str]:
    """Read the maze from a file and return the grid, entry, exit, and path."""
    with open(file_path, 'r') as file:
        lines = [line.strip() for line in file.readlines() if line.strip()]

    # Parse the maze grid (hex digits)
    maze = []
    for line in lines[:-3]:  # Last 3 lines are entry, exit, and path
        row = [int(c, 16) for c in line.strip()]
        maze.append(row)

    # Parse entry and exit coordinates
    entry = tuple(map(int, lines[-3].split(',')))
    exit_ = tuple(map(int, lines[-2].split(',')))

    # Parse the path (directions string)
    path = lines[-1]

    return maze, entry, exit_, path


def get_logo_cells(maze_width: int,
                   maze_height: int) -> set[tuple[int, int]]:
    """Generate the set of cells that form the 42 logo."""
    MIN_WIDTH = 11
    MIN_HEIGHT = 9
    logo_position = set()

    if maze_width < MIN_WIDTH or maze_height < MIN_HEIGHT:
        return logo_position

    center_x = (maze_width // 2) - 4
    center_y = (maze_height // 2) - 3

    logo_cells = [
            (3, 0),                                     (6, 0), (7, 0),
            (2, 1),                 (3, 1),     (5, 1),                 (8, 1),
            (1, 2),                 (3, 2),                             (8, 2),
            (0, 3),                                             (7, 3),
            (0, 4), (1, 4), (2, 4), (3, 4),             (6, 4),
                                    (3, 5),     (5, 5),
                                    (3, 6),     (5, 6), (6, 6), (7, 6), (8, 6)
        ]

    for logo_x, logo_y in logo_cells:
        x = center_x + logo_x
        y = center_y + logo_y
        logo_position.add((x, y))

    return logo_position


def find_shortest_path(maze: list[list[int]],
                       entry: tuple[int, int],
                       exit_: tuple[int, int],
                       logo_cells: set[tuple[int, int]]
                       ) -> list[tuple[int, int]]:
    """Find the shortest path from entry to exit using BFS."""
    height = len(maze)
    width = len(maze[0]) if height > 0 else 0

    # Directions: (dx, dy)
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]  # North, East, South, West

    # Queue for BFS: stores (x, y, path)
    queue = deque()
    queue.append((entry[0], entry[1], [entry]))

    # Visited set to avoid revisiting cells
    visited = set()
    visited.add(entry)

    while queue:
        x, y, path = queue.popleft()

        # Check if we've reached the exit
        if (x, y) == exit_:
            return path

        # Explore neighbors
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                if (nx, ny) in logo_cells:
                    continue  # Skip logo cells
                if (nx, ny) not in visited:
                    # Check if the wall between (x,y) and (nx,ny) is open
                    if dx == 1:  # East
                        if not (maze[y][x] & 0b0010):  # East wall is open
                            visited.add((nx, ny))
                            queue.append((nx, ny, path + [(nx, ny)]))
                    elif dx == -1:  # West
                        if not (maze[y][x] & 0b1000):  # West wall is open
                            visited.add((nx, ny))
                            queue.append((nx, ny, path + [(nx, ny)]))
                    elif dy == -1:  # North
                        if not (maze[y][x] & 0b0001):  # North wall is open
                            visited.add((nx, ny))
                            queue.append((nx, ny, path + [(nx, ny)]))
                    elif dy == 1:  # South
                        if not (maze[y][x] & 0b0100):  # South wall is open
                            visited.add((nx, ny))
                            queue.append((nx, ny, path + [(nx, ny)]))
    return []  # No path found


def path_to_directions(path: list[tuple[int, int]]) -> str:
    """Convert a path (list of coordinates)
    to a string of directions (N, E, S, W)."""
    if not path or len(path) < 2:
        return ""

    directions = []
    for i in range(len(path) - 1):
        x1, y1 = path[i]
        x2, y2 = path[i + 1]

        if x2 == x1 + 1:  # East
            directions.append('E')
        elif x2 == x1 - 1:  # West
            directions.append('W')
        elif y2 == y1 - 1:  # North
            directions.append('N')
        elif y2 == y1 + 1:  # South
            directions.append('S')

    return ''.join(directions)


def main():
    maze_file = Path("maze.txt")
    if not maze_file.exists():
        print(f"Error: File {maze_file} not found.")
        return

    maze, entry, exit_, stored_path = read_maze_file(maze_file)
    print(f"Maze size: {len(maze[0])}x{len(maze)}")
    print(f"Entry: {entry}, Exit: {exit_}")
    print(f"Stored path: {stored_path}")

    # Get logo cells (if any)
    logo_cells = get_logo_cells(len(maze[0]), len(maze))

    # Find the shortest path using BFS
    shortest_path = find_shortest_path(maze, entry, exit_, logo_cells)
    if not shortest_path:
        print("❌ No path found from entry to exit.")
        return

    # Convert the shortest path to directions
    shortest_path_directions = path_to_directions(shortest_path)
    print(f"Computed shortest path: {shortest_path_directions}")

    # Compare the stored path to the computed shortest path
    if stored_path == shortest_path_directions:
        print("✅ Test passed: Stored path matches the shortest path.")
    else:
        print(f"❌ Test failed: Stored path '{stored_path}' does not match " +
              f"the shortest path '{shortest_path_directions}'.")


if __name__ == "__main__":
    main()
