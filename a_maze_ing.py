#!/usr/bin/env python3

import sys
from pathlib import Path
from backend.maze_generator import MazeGenerator


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    config_file_path = Path(sys.argv[1])
    maze_generator = MazeGenerator(config_file_path)

    # Generate the maze
    maze_generator.generate()

    # Print the maze in ASCII format for visualization
    maze_generator.print_maze()

    # Save the maze to a file
    maze_generator.save_to_file(maze_generator.output_file)
    print(f"Maze saved to {maze_generator.output_file}")


if __name__ == "__main__":
    main()
