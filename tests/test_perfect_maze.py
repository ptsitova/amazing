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


def get_logo_cells(maze_width: int, maze_height: int) -> set[tuple[int, int]]:
    """Generate the set of cells that form the 42 logo."""
    MIN_WIDTH = 11
    MIN_HEIGHT = 9
    logo_position = set()

    if maze_width < MIN_WIDTH or maze_height < MIN_HEIGHT:
        return logo_position  # No logo if maze is too small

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


def is_maze_perfect(maze: list[list[int]],
                    entry: tuple[int, int],
                    exit_: tuple[int, int]) -> bool:
    """Check if the maze is perfect
    (no cycles, exactly one path between any two non-logo cells)."""
    height = len(maze)
    width = len(maze[0]) if height > 0 else 0

    # Get logo cells (if any)
    logo_cells = get_logo_cells(width, height)

    # Directions: (dx, dy, wall_bit_current, wall_bit_neighbor)
    directions = [
        (0, -1, 0b0001, 0b0100),  # North
        (1, 0, 0b0010, 0b1000),   # East
        (0, 1, 0b0100, 0b0001),   # South
        (-1, 0, 0b1000, 0b0010),  # West
    ]

    # Check 1: All non-logo cells are reachable from the entry (connected)
    visited = set()
    queue = deque([entry])
    visited.add(entry)

    while queue:
        x, y = queue.popleft()
        for dx, dy, wall_bit_current, wall_bit_neighbor in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                # Skip logo cells
                if (nx, ny) in logo_cells:
                    continue
                # Check if the wall between (x,y) and (nx,ny) is open
                if not (maze[y][x] & wall_bit_current):
                    if (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append((nx, ny))

    # All non-logo cells should be visited
    all_non_logo_cells = {
        (x, y) for y in range(height) for x in range(width)
        if (x, y) not in logo_cells
    }
    if visited != all_non_logo_cells:
        print("❌ Maze is not connected (some cells are unreachable).")
        print(f"   Visited: {len(visited)}, " +
              f"Expected: {len(all_non_logo_cells)}")
        return False

    # Check 2: No cycles (exactly one path between any two cells)
    # TRICK: in a perfect maze, the number of open walls = non-logo cells - 1
    # Count only East and South walls to avoid double-counting
    edge_count = 0
    for y in range(height):
        for x in range(width):
            if (x, y) in logo_cells:
                continue
            # Count East walls
            if x + 1 < width and (x + 1, y) not in logo_cells:
                if not (maze[y][x] & 0b0010):  # East wall is open
                    edge_count += 1
            # Count South walls
            if y + 1 < height and (x, y + 1) not in logo_cells:
                if not (maze[y][x] & 0b0100):  # South wall is open
                    edge_count += 1

    # In a perfect maze, edge_count = (number of non-logo cells) - 1
    non_logo_cells_count = width * height - len(logo_cells)
    expected_edges = non_logo_cells_count - 1
    if edge_count != expected_edges:
        print("❌ Maze has cycles or is disconnected " +
              f"(edges: {edge_count}, expected: {expected_edges}).")
        return False

    print("✅ Maze is perfect (connected and acyclic, logo cells excluded).")
    return True


def main():
    maze_file = Path("maze.txt")
    if not maze_file.exists():
        print(f"Error: File {maze_file} not found.")
        return

    maze, entry, exit_, path = read_maze_file(maze_file)
    print(f"Maze size: {len(maze[0])}x{len(maze)}")
    print(f"Entry: {entry}, Exit: {exit_}")
    print(f"Path: {path}")

    if is_maze_perfect(maze, entry, exit_):
        print("✅ Test passed: Maze is perfect.")
    else:
        print("❌ Test failed: Maze is not perfect.")


if __name__ == "__main__":
    main()
