from front_end.menu import create_initial_state, run_menu
import sys
from pathlib import Path
from back_end.maze_generator import MazeGenerator, MazeError
# from maze_generator import MazeGenerator, MazeError
from back_end.config_parser import ConfigError
from back_end.save_to_file import write_maze, SaveToFileError


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        sys.exit(1)

    config_file_path = Path(sys.argv[1])

    # ---------------------------------------------------------------GENERATION
    try:
        maze_generator = MazeGenerator(config_file_path)

    except ConfigError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    except MazeError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    # -------------------------------------------------------------SAVE TO FILE
    try:
        write_maze(maze_generator, maze_generator.output_file)
        print(f"Maze saved to {maze_generator.output_file}")
    except SaveToFileError as e:
        print(f"ERROR: {e}")
    # ------------------------------------------------------------VISUALIZATION
    try:
        maze_state = create_initial_state(maze_generator.output_file)
    except FileNotFoundError as error:
        print(f"Maze file error: {error}")
        return
    except PermissionError as error:
        print(f"Maze file permission error: {error}")
        return
    except ValueError as error:
        print(f"Maze data error: {error}")
        return
    except Exception as error:
        print(f"Unexpected error: {error}")
        return

    # --------------------------------------------------------------MENU RENDER
    try:
        run_menu(maze_state)
    except KeyboardInterrupt:
        print()
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
