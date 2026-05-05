"""""""""
MazeState dataclass

Simple reason we use a dataclass here:
 It gives a clear, typed object for the maze data.
 Easier to read and work with than a generic dict.
 Static type checkers (mypy) know each field type, so
    you avoid many false type errors and don't need casts.

We put the class in a small shared module so other parts
of the app can import the type without creating import loops.

"""""""""

from dataclasses import dataclass


@dataclass
class MazeState:
    maze_grid: list[list[int]]
    maze_entry: tuple[int, int]
    maze_exit: tuple[int, int]
    maze_path: list[tuple[int, int]]
    show_path: bool = False
    color_index: int = 0
