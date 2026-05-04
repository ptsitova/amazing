from typing import List, Tuple


def load_from_hex(filename: str) -> Tuple[List[List[int]], Tuple[int, int], Tuple[int, int], str]:
    try:
        with open(filename, "r") as file:
            lines = []
            for line in file:
                stripped = line.strip()
                if stripped != "":
                    lines.append(stripped)
    except FileNotFoundError:
        raise ValueError("File not found: " + filename)

    if len(lines) < 3:
        raise ValueError("Invalid file format: not enough lines")

    path = lines[-1]
    exit_line = lines[-2]
    entry_line = lines[-3]
    grid_lines = lines[:-3]

    def parse_coord(text):
        parts = text.split(",", 1)

        if len(parts) != 2:
            raise ValueError("Invalid coordinate format: expected 'x, y'")

        try:
            x = int(parts[0].strip())
            y = int(parts[1].strip())
        except ValueError:
            raise ValueError("Invalid coordinate values: expected integers")

        return x, y

    entry = parse_coord(entry_line)
    exit_node = parse_coord(exit_line)

    grid = []
    expected_row_length = None

    for row_text in grid_lines:
        row = []

        for char in row_text:
            try:
                value = int(char, 16)
            except ValueError:
                raise ValueError("Invalid hex digit in grid: " + char)

            row.append(value)

        if expected_row_length is None:
            expected_row_length = len(row)
        elif len(row) != expected_row_length:
            raise ValueError("Invalid grid: all rows must have the same length")

        grid.append(row)

    if len(grid) == 0:
        raise ValueError("Invalid grid: empty maze")

    return grid, entry, exit_node, path


def path_string_to_points(entry: Tuple[int, int], path_string: str) -> List[Tuple[int, int]]:
    """Convert a compact path string (e.g. 'EESSW') into list of (x,y) points.

    Kept here as a small utility used by the renderer/runner. If in the
    future you need full pathfinding, extract into a separate module.
    """
    points: List[Tuple[int, int]] = []
    direction_map = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    cx, cy = entry if entry else (0, 0)
    points.append((cx, cy))

    for char in (path_string or "").upper():
        if char in direction_map:
            dx, dy = direction_map[char]
            cx, cy = cx + dx, cy + dy
            points.append((cx, cy))
    return points
