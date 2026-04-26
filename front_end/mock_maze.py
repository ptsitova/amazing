# Grid representation: each number is a bitmask (1=N, 2=E, 4=S, 8=W)
# This is a valid 5x5 perfect maze for testing purposes
# But in real amaz data for GRID will be randomly creat
GRID = [
    [9, 5, 5, 5, 3],
    [10, 11, 13, 7, 10],
    [10, 10, 9, 5, 2],
    [10, 12, 6, 11, 10],
    [12, 5, 5, 4, 6]
]

# Entry and Exit points as (column, row)
ENTRY = (0, 0)
EXIT = (4, 4)

# Shortest path coordinates for the 'S' key functionality
SOLUTION = [
    (0, 0), (0, 1), (0, 2), (0, 3), (0, 4),
    (1, 4), (2, 4), (3, 4), (3, 3), (2, 3),
    (2, 2), (3, 2), (4, 2), (4, 3), (4, 4)
]

# Maze dimensions
WIDTH = 5
HEIGHT = 5
