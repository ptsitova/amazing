from front_end.hex_converter import load_from_hex
from front_end.path_algo import Pathfinder
from front_end.renderer import MazeRenderer

def main():
    # Load data
    try:
        grid, entry, exit_node, path_str = load_from_hex("front_end/01test_maze.txt")
    except Exception as e:
        print(f"Error loading maze: {e}")
        return
    
    solver = Pathfinder(grid)
    if path_str:
        points = solver.get_points_from_string(entry, path_str)
    else:
        points = solver.find_bfs_path(entry, exit_node)
        
    # Renderer
    view = MazeRenderer(grid)
    view.render(entry, exit_node, points)

if __name__ == "__main__":
    main()
