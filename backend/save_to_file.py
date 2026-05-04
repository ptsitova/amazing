from pathlib import Path
from backend.maze_generator import MazeGenerator

def write_maze(maze_generator: MazeGenerator,
               output_path: Path) -> None:
    """Write the maze to maze.txt file using required format."""
    with open(output_path, 'w') as file:
        # Write generated maze using one hexadecimal digit per cell.
        hex_maze: str = ""
        for row in maze_generator.maze:
            hex_maze = ''.join(f"{cell:X}" for cell in row)
            hex_maze += "\n"
        file.write(hex_maze + "\n")

        # # Write entry and exit.
        # ex, ey = maze.entry
        # fx, fy = maze.exit
        # file.write(f"{ex},{ey}\n")
        # file.write(f"{fx},{fy}\n")

        # # Write shortest path.
        # file.write("".join(path) + "\n")
