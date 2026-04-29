# Import your own modules from front_end folder
from front_end.mock_maze import GRID
from front_end.renderer import draw_maze
from front_end.file_output import save_to_hex
from front_end.config_parser import read_config


def main():
    print("--- A-MAZE-ING Integrator Starting ---")

    # Use the function from your new config_parser.py file
    w, h = read_config("config.txt")
    print(f"Config loaded: {w}x{h}")

    # Visual part
    print("\nVisualizing from mock data:")
    draw_maze(GRID)

    # File part
    output_name = "test_maze.txt"
    save_to_hex(output_name)
    print(f"\nSuccess: Maze exported to {output_name}")


if __name__ == "__main__":
    main()
