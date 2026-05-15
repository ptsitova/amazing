def one_step_in_path(
        point: tuple[int, int], step: tuple[int, int]) -> tuple[int, int]:
    """one step and return result"""
    point_x, point_y = point
    step_x, step_y = step
    return point_x + step_x, point_y + step_y


# -------------------------------------------- parse str to coords
def path_string_to_points(
    entry: tuple[int, int],
    path_string: str,
) -> list[tuple[int, int]]:

    points: list[tuple[int, int]] = []
    direction_map = {"N": (0, -1), "S": (0, 1), "E": (1, 0), "W": (-1, 0)}
    if entry:
        current_x, current_y = entry
    points.append((current_x, current_y))
# ------------------------------------------check in dict letter for direction
# ---------use () for current_x, current_y to send tulp to parameters next fnc
    for step_char in path_string.upper():
        if step_char in direction_map:
            current_x, current_y = one_step_in_path(
                (current_x, current_y),
                direction_map[step_char],
            )
            points.append((current_x, current_y))
    return points


def load_from_hex(filename: str) -> (
        tuple[list[list[int]], tuple[int, int], tuple[int, int], str]):
    try:
        with open(filename, "r") as file:
            file_lines = []
            for raw_line in file:
                stripped_line = raw_line.strip()
                if stripped_line != "":
                    file_lines.append(stripped_line)
    except FileNotFoundError:
        raise FileNotFoundError("File not found: " + filename)

    if len(file_lines) < 3:
        raise ValueError("Invalid file format: not enough lines")

    path_string = file_lines[-1]
    exit_line_str = file_lines[-2]
    entry_line_str = file_lines[-3]
    grid_text_lines = file_lines[:-3]

    def parse_coord(coord_text: str) -> tuple[int, int]:
        parts = coord_text.split(",", 1)

        if len(parts) != 2:
            raise ValueError(f"Invalid coordinate format:"
                             f"expected 'x, y', got: '{coord_text}'")
        try:
            x_coord = int(parts[0].strip())
            y_coord = int(parts[1].strip())
        except ValueError:
            raise ValueError("Invalid coordinate values: expected integers")

        return x_coord, y_coord

    entry_node = parse_coord(entry_line_str)
    exit_node = parse_coord(exit_line_str)

    grid = []
    expected_row_length = None

    for row_text in grid_text_lines:
        row: list[int] = []

        for hex_char in row_text:
            try:
                cell_value = int(hex_char, 16)
            except ValueError:
                raise ValueError("Invalid hex digit in grid: " + hex_char)

            row.append(cell_value)
# ----------------------------------------------Safe len of first row in grid
        if expected_row_length is None:
            expected_row_length = len(row)
        elif len(row) != expected_row_length:
            raise ValueError(
                "Invalid grid: all rows must have the same length"
            )

        grid.append(row)

    if len(grid) == 0:
        raise ValueError("Invalid grid: empty maze")

    return grid, entry_node, exit_node, path_string
