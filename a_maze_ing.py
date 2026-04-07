def draw_maze(maze):
    for y in range(len(maze)):
        top_line = '*'
        for x in range(len(maze[y])):
            top, _, _, _ = cell_to_ascii(maze[y][x])
            top_line += top
        print(top_line)

        middle_line = ''
        for x in range(len(maze[y])):
            _, right, _, left = cell_to_ascii(maze[y][x])
            middle_line += left + '   '
        middle_line += right
        print(middle_line)

    bottom_line = '*'
    for x in range(len(maze[0])):
        _, _, bottom, _ = cell_to_ascii(maze[-1][x])
        bottom_line += bottom
    print(bottom_line)


class Cell:
    def __init__(self):
        self.north = True
        self.east = True
        self.south = True
        self.west = True


def cell_to_ascii(cell):
    top = '---*' if cell.north else '   *'
    right = '|' if cell.east else ' '
    bottom = '---*' if cell.south else '   *'
    left = '|' if cell.west else ' '

    return top, right, bottom, left


# Example usage
width, height = 15, 15
maze = [[Cell() for _ in range(width)] for _ in range(height)]
draw_maze(maze)
