
*This project has been created as part of the 42 curriculum by nkot, ptsitova.*

# A-Maze-ing — This is the way

## Description
Short: a maze generator and solver. The goal is to implement a maze generation algorithm and provide code for generation, solving, and rendering.

## Instructions
- Run: `python3 a_maze_ing.py`
- Main modules: `backend/` (core logic) and `front_end/` (rendering, converters, menu).
- Configuration: see the "Config file" section below.

## Resources
*ptsitova:*
- [Graph theory](https://en.wikipedia.org/wiki/Graph_theory)
- [Maze generation algorithm](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Depth-first search algorithm](https://en.wikipedia.org/wiki/Depth-first_search)


*nkot:*
- [dataclasses](https://www.geeksforgeeks.org/python/data-classes-in-python-an-introduction/)

## Config file
Complete structure and format of `config.txt`:
```text
# It is a plain text file that defines the maze generation options.
# The configuration file must contain one ‘KEY=VALUE‘ pair per line.
# You may add additional keys (e.g., seed, algorithm, display mode) if useful.
# Lines starting with # are comments and must be ignored.
#
# The following keys are mandatory:
WIDTH=15
HEIGHT=15
ENTRY=0,0
EXIT=14,13
OUTPUT_FILE=maze.txt
PERFECT=TruE
```

## Maze generation algorithm
- Chosen algorithm: Depth-First Search (recursive backtracker).
- Why: simple to implement, produces dense and interesting mazes, and is easy to modify.

## Reusable parts
- `backend/maze_generator.py` — maze generation module (reusable).
- `backend/maze_solver.py` — maze solving module (can be used independently).

## Team & Project management
- Roles:
  - nkot — visual rendering maze.txt, interface for menu
  - pptsitova — generator development, algorithms
- Planning:
	- Plan: select algorithm → implement generator → implement rendering → write tests.
	- The plan evolved during development.
- Retrospective:
	- What went well: task distribution and iterative verification of the algorithm.
	- Improvements: more formal tests and CI integration.
- Tools used: Python 3, flake8, mypy (optional).

