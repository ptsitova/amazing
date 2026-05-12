from pathlib import Path
from back_end.maze_generator import MazeGenerator


class SaveToFileError(Exception):
    pass


def write_maze(maze_generator: MazeGenerator,
               output_path: Path) -> None:
    """Write the maze to maze.txt file using required format."""
    # print(maze_generator.maze)
    try:
        with open(output_path, 'w') as file:
            # --------------------Write generated maze using hexadecimal digits
            for row in maze_generator.maze:
                line = ''.join(f"{cell:X}" for cell in row)
                file.write(line + '\n')
            file.write('\n')

            # ------------------------------------Write entry coordinates (x,y)
            file.write(f"{maze_generator.entry[0]}," +
                       f"{maze_generator.entry[1]}\n")

            # -------------------------------------Write exit coordinates (x,y)
            file.write(f"{maze_generator.exit[0]},{maze_generator.exit[1]}\n")

            # # --------------------------------------------Write shortest path
            if (not maze_generator.shortest_path or
                    len(maze_generator.shortest_path) < 2):
                file.write("")
                return

            directions = []
            for i in range(len(maze_generator.shortest_path) - 1):
                x1, y1 = maze_generator.shortest_path[i]
                x2, y2 = maze_generator.shortest_path[i + 1]

                if x2 == x1 + 1:  # ---------------------------------------East
                    directions.append('E')
                elif x2 == x1 - 1:  # -------------------------------------West
                    directions.append('W')
                elif y2 == y1 - 1:  # ------------------------------------North
                    directions.append('N')
                elif y2 == y1 + 1:  # ------------------------------------South
                    directions.append('S')

            file.write("".join(directions) + "\n")
    except PermissionError:
        raise SaveToFileError(f"Permissions to file {output_path} are denied.")
