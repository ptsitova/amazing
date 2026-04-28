from front_end.mock_maze import GRID


def draw_maze(maze):
    for row in maze:
        # Render the top horizontal boundaries (North walls)
        top_line = ""
        for cell in row:
            # If bit 1 is set, draw a wall. Otherwise, leave a gap for passage.
            if cell & 1:
                top_line += "+---"
            else:
                top_line += "+   "
        print(top_line + "+")

        # Render the vertical boundaries (West and East walls)
        middle_line = ""
        # cell != last sell in row prev. itteration
        for cell in row:
            # If bit 8 is set, draw a wall on the left side.
            if cell & 8:
                middle_line += "|   "
            else:
                middle_line += "    "

        # Check the last cell's East wall (2) to close the row visualization
        if row[-1] & 2:
            middle_line += "|"
        else:
            middle_line += " "
        print(middle_line)

    # Render the very last bottom boundary of the maze (South walls)
    bottom_line = ""
    for cell in maze[-1]:
        # If bit 4 is set, draw the bottom wall.
        if cell & 4:
            bottom_line += "+---"
        else:
            bottom_line += "+   "
    print(bottom_line + "+")


if __name__ == "__main__":
    draw_maze(GRID)
