from front_end.menu import create_initial_state, run_menu


def main() -> None:
    """Run the maze app."""
    # Create initial state 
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

    # interactive menu
    try:
        run_menu(maze_state)
    except KeyboardInterrupt:
        print()
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
