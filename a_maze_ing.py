from front_end.menu import create_initial_state, run_menu


def main() -> None:
    """""""""""""""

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
