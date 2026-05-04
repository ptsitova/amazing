#!/usr/bin/env python3

import sys
from pathlib import Path
from backend.maze_generator import MazeGenerator, MazeError
from backend.config_parser import ConfigError
from backend.save_to_file import write_maze


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    config_file_path = Path(sys.argv[1])

    # Parse config file and generate the maze
    try:
        maze_generator = MazeGenerator(config_file_path)
        
    except ConfigError or MazeError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    # Print the maze in ASCII format for visualization
    # maze_generator.print_maze()

    # Save the maze to a file
    write_maze(maze_generator, maze_generator.output_file)
    print(f"Maze saved to {maze_generator.output_file}")


if __name__ == "__main__":
    main()
