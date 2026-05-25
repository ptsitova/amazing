from front_end.hex_converter import load_from_hex, path_string_to_points
from front_end.renderer import MazeRenderer
from front_end.state import MazeState
from back_end.maze_generator import MazeGenerator
from back_end.save_to_file import write_maze
from pathlib import Path
import time
import sys

WALL_COLORS = [
    ("Purple", "\033[105m  \033[0m"),
    ("Blue", "\033[104m  \033[0m"),
    ("Cyan", "\033[106m  \033[0m"),
    ("Yellow", "\033[103m  \033[0m"),
    ("Gray", "\033[100m  \033[0m"),
]
"""""""""""""""""""""""""""""""""""""""
=========== 2 ===========
a function that extracts the required data
and after it we put data in a box MazeState

"""""""""""""""""""""""""""""""""""""""


def load_maze_from_file(maze_file: str) -> (
    tuple[
        list[list[int]],
        tuple[int, int],
        tuple[int, int],
        list[tuple[int, int]],
    ]
):
    """Read maze grid, entry, exit, and path from file"""
    grid, entry_node, exit_node, path_str = load_from_hex(maze_file)
    # Convert path string to list of coordinates
    if path_str:
        path_points = path_string_to_points(entry_node, path_str)
    return grid, entry_node, exit_node, path_points


"""""""""""""""""""""""""""""""""""""""
=========== 1 ===========
function that return dataclass for initial maze

"""""""""""""""""""""""""""""""""""""""


def create_initial_state(name_f: str) -> MazeState:
    """Create MazeSatate obj with maze data and default settings"""
    maze_grid, maze_entry, maze_exit, maze_path = load_maze_from_file(name_f)

    return MazeState(
        maze_grid=maze_grid,
        maze_entry=maze_entry,
        maze_exit=maze_exit,
        maze_path=maze_path,
        show_path=False,
        color_index=1,
    )


"""""""""""""""

 Draw the maze on screen with current settings

"""""""""""""""


def display_maze(maze_state: MazeState) -> None:

    # Clear screen (also J3 clean all)\n
    print("\033[2J\033[H", end="")

    # if True we show the path
    if maze_state.show_path:
        path_to_show = maze_state.maze_path
    else:
        path_to_show = []

    # Get current wall color
    current_color = WALL_COLORS[maze_state.color_index][1]

    # pase tuple of grid and color
    renderer = MazeRenderer(maze_state.maze_grid, wall_color=current_color)
    renderer.render(
        maze_state.maze_entry,
        maze_state.maze_exit,
        path_to_show,
    )


"""""""""""""""""""""""""""""""""""""""

Read maze file again and update state

"""""""""""""""""""""""""""""""""""""""


def reload_maze_data(maze_state: MazeState) -> None:

    maze_generator = MazeGenerator(Path("config.txt"))
    write_maze(maze_generator, Path(maze_generator.output_file))
# here we implement algo part
    maze_grid, maze_entry, maze_exit, maze_path = load_maze_from_file(
        maze_generator.output_file)
    maze_state.maze_grid = maze_grid
    maze_state.maze_entry = maze_entry
    maze_state.maze_exit = maze_exit
    maze_state.maze_path = maze_path


def move_to_next_color(maze_state: MazeState) -> None:
    """Switch wall color to the next option"""
    maze_state.color_index = (maze_state.color_index + 1) % len(WALL_COLORS)


"""""""""""""""""""""""""""""""""""""""

Here we run menu for user and use dict with valid data

"""""""""""""""""""""""""""""""""""""""


# \033[F up to one line
# \033[K and clean it
def clear_lines(n):
    for _ in range(n):
        sys.stdout.write("\033[F\033[K")
    sys.stdout.flush()


def run_menu(maze_state: MazeState) -> None:
    # Show maze at start
    display_maze(maze_state)
    print()

    while True:
        # Show menu
        print("== A-Maze-ing ==")
        print("1. Reload maze from file")
        print("2. Show or hide the path")
        print("3. Change wall colors")
        print("4. Exit")
        print()
        # ANY wrong data from input
        choice = input("Choose an option: ").strip()
        MENU_HEIGHT = 7

        if not choice.isdigit() or choice not in ["1", "2", "3", "4"]:
            clear_lines(MENU_HEIGHT)

            print("===============================")
            print("  WRONG INPUT. Pick: 1,2,3,4")
            print("===============================")
            time.sleep(1)
            sys.stdout.write("\033[?25l")
            clear_lines(3)
            continue
        clear_lines(MENU_HEIGHT)
# -------------------------------------------------------------------------
        if choice == "1":
            # User wants a new maze
            try:
                reload_maze_data(maze_state)
                display_maze(maze_state)
                print()
            except FileNotFoundError as error:
                print(f"Maze file error: {error}")
            except ValueError as error:
                print(f"Maze data error: {error}")

        elif choice == "2":
            # Use switcher for bool value of path
            maze_state.show_path = not maze_state.show_path
            display_maze(maze_state)
            print()

        elif choice == "3":
            # change wall color
            move_to_next_color(maze_state)
            display_maze(maze_state)
            print()

        elif choice == "4":
            # wants to exit
            print("\033[2J\033[H", end="")
            break
