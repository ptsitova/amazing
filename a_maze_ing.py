# a_maze_ing.py

from front_end.mock_maze import GRID
from front_end.renderer import MazeVisualizer
from front_end.file_output import save_to_hex
from front_end.config_parser import read_config


def main():
    try:
        w, h = read_config("config.txt")
    except Exception:
        print("file error bla bla")

    visualizer = MazeVisualizer(GRID)
    visualizer.draw_maze()

    try:
        save_to_hex("test_maze.txt", GRID)
    except:
        pass


if __name__ == "__main__":
    main()
