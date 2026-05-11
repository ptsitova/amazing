from front_end.menu import create_initial_state, run_menu
import sys
from pathlib import Path
from back_end.maze_generator import MazeGenerator, MazeError
from back_end.config_parser import ConfigError
from back_end.save_to_file import write_maze, SaveToFileError


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    config_file_path = Path(sys.argv[1])

    # Parse config file and generate the maze
    try:
        maze_generator = MazeGenerator(config_file_path)

    except ConfigError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    except MazeError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    # Save the maze to a file
    try:
        write_maze(maze_generator, maze_generator.output_file)
        print(f"Maze saved to {maze_generator.output_file}")
    except SaveToFileError as e:
        print(f"ERROR: {e}")

    """""""""""""""
    MY PART
    1) Run the maze app
    2) ONLY if data for Maze is corect we go to the next step

    """""""""""""""
    try:
        maze_state = create_initial_state()
    except FileNotFoundError as error:
        print(f"Maze file error: {error}")
        return
    except ValueError as error:
        print(f"Maze data error: {error}")
        return
    except Exception as error:
        print(f"Unexpected error: {error}")
        return

    # We got our data for a Maze and run interactive menu
    try:
        run_menu(maze_state)
    except KeyboardInterrupt:
        print()
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
