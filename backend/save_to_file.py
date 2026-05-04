from pathlib import Path
from backend.maze_generator import MazeGenerator

def write_maze(maze_generator: MazeGenerator,
               output_path: Path) -> None:
    """Write the maze to maze.txt file using required format."""
    print(maze_generator.maze)
    with open(output_path, 'w') as file:
        # Write generated maze using one hexadecimal digit per cell.
        for row in maze_generator.maze:
            line = ''.join(f"{cell:X}" for cell in row)
            file.write(line + '\n')
        file.write('\n')

        # Write entry coordinates (x,y)
        file.write(f"{maze_generator.entry[0]},{maze_generator.entry[1]}\n")

        # Write exit coordinates (x,y)
        file.write(f"{maze_generator.exit[0]},{maze_generator.exit[1]}\n")

        # Write placeholder for the shortest path (e.g., "SWES")
        file.write("SWES\n")

        # # Write shortest path.
        # file.write("".join(path) + "\n")
