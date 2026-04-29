# from mock_maze import GRIDe
import random


class MazeVisualizer:
    def __init__(self, maze_grid):
        self.maze = maze_grid
        self.reset = "\033[0m"
        colors = [
            "\033[31m", "\033[32m", "\033[33m", "\033[34m", "\033[35m", "\033[36m"
            ]
        self.current_color = random.choice(colors)

    def draw_maze(self):
        for row in self.maze:
            # Render the top horizontal boundaries (North walls)
            top_line = ""
            for cell in row:
                # If bit 1 is set, draw a wall
                if cell & 1:
                    top_line += f"{self.current_color}+---{self.reset}"
                else:
                    top_line += "+   "
            print(top_line + "+")

            # Render the vertical boundaries (West and East walls)
            middle_line = ""
            # cell != last sell in row prev. itteration
            for cell in row:
                # bit 8 is set, draw a wall on the left side.
                if cell & 8:
                    middle_line += "|   "
                else:
                    middle_line += "    "

            # Check the last cell's East wall (2) to close the row visual
            if row[-1] & 2:
                middle_line += "|"
            else:
                middle_line += " "
            print(middle_line)

        # Render the very last bottom boundary of the maze (South walls)
        bottom_line = ""
        for cell in self.maze[-1]:
            # If bit 4 is set, draw the bottom wall.
            if cell & 4:
                bottom_line += "+---"
            else:
                bottom_line += "+   "
        print(bottom_line + "+")


if __name__ == "__main__":
    visualizer = MazeVisualizer(GRID)
    visualizer.draw_maze()
