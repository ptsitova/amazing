*This project has been created as part of the 42 curriculum by nkot, ptsitova.*

# A-Maze-ing

## Description
A-Maze-ing is a graphical maze generator and viewer.
It is the first project to test not only our applied Python skills but also our teamwork, as it is our first group project.

The program involves several key steps, including:
	- Reading and parsing a configuration file;
	- Implementing an algorithm to generate the maze, accounting for various constraints;
	- Writing an algorithm to solve the maze;
	- Creating a virtual environment;
	- Displaying information in the terminal;
	- Exporting a reusable module by creating a package for it.


**The TL;DR version:** a maze generator, solver and renderer. The goal is to implement a maze generation algorithm and provide code for generation, solving, and rendering.

## Instructions

### Configuration
The project directory contains a file named config.txt. Each line in this file defines an aspect of the maze:
```
WIDTH=20				# Width of the maze.
HEIGHT=20				# Height of the maze.
ENTRY=0,0				# Entry, expressed as 2D coordinates.
EXIT=19,19				# Exit, expressed as 2D coordinates.
OUTPUT_FILE=Maze.txt	# Name of the output file.
PERFECT=True			# Whether the maze should be perfect or not.
# SEED=42 				# Seed to control the random methods used in algorithms.

	# Mazes generated with the same seed will have the same layout.
	# Can be left out of the file to generate a random seed on program start.
```

### Install and run
> Before installing anything, it'd be best to make and activate a virtual environment.

You can install virtual environment with the name .venv manually:
```bash
python3 -m venv .venv
```
Or you can run:
```bash
make venv
```

To install dependencies and run the program, execute these commands:
```bash
make install
make run
```
The terminal window will clear, and the maze will be generated along with a menu explaining how to interact with it.

Close the program by selecting Exit or closing the terminal window.

Menu Options:

	Regenerate:	Generate the maze again, with a new layout if no seed was provided.
	Color:		Cycle through 5 colors for the maze walls.
	Path:		Display a path from the start point to the end point of the maze.
	Exit:		Close the program.

### Building the package
Use `make build` to create a mazegen package that can be installed via pip.

Ensure the build module is installed with:
```bash
pip install build
```
But if you ran `make install` build module should be already up to date on your system.

The standalone maze does not use any configuration: simply supply the arguments (such as HEIGHT, WIDTH, etc) when initializing it.

The maze generation logic is encapsulated in a ``MazeGenerator`` class. This class is a part of a standalone Python module ``maze_generator.py`` that can be imported and reused in other projects.

To instantiate the Generator:
```python
from maze_generator import MazeGenerator

# Create a maze generator with custom parameters
generator = MazeGenerator(
    width=20,
    height=20,
    entry=(0, 0),
    exit=(19, 19),
    seed=42,
    perfect=True
)
```

You can access generated maze via ```maze_generator.maze```, and the shortest path between the entry and exit coordinates (solution of the maze) via ```maze_generator.shortest_path```.

## Resources
Like most projects, we relied on resources such as GeeksforGeeks, W3Schools, and AI assistance (Mistral by *ptsitova* and Copilot by *nkot*). We also learned a great deal from discussions with our peers and by evaluating the A-Maze-ing project multiple times. Special thanks to *vvissche*, *sde-koni*, *mswietli*, *ekramer*, and others.

While working on the backend, *ptsitova* dove deep into Wikipedia, exploring graph theory concepts—vertices, edges, and the many maze generation algorithms (there are so many!).
- [Graph theory](https://en.wikipedia.org/wiki/Graph_theory)
- [Maze generation algorithm](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Depth-first search algorithm](https://en.wikipedia.org/wiki/Depth-first_search)

*nkot* focused on the visual aspects of the project, deepening her understanding of dataclasses and how to use them to store data effectively.
- [dataclasses](https://www.geeksforgeeks.org/python/data-classes-in-python-an-introduction/)
- [ANSI Escape Codes](https://jakob-bagterp.github.io/colorist-for-python/ansi-escape-codes/introduction/)
- [Enumerate() function](https://www.geeksforgeeks.org/python/enumerate-in-python/)
- [zip() function](https://www.w3schools.com/python/ref_func_zip.asp)

## Additional Info

### Maze generation algorithm and maze solving algorithm
Two algorithms are central to this project: Depth-First Search (DFS) and Breadth-First Search (BFS).

	- DFS traverses branches of a graph fully before returning to the root. It is ideal for creating long, random branches, such as those in maze generation. It was chosen because it is simple in its implementation, easy to modify and can be also used as a maze solver for perfect mazes.

	- BFS traverses the nodes closest to the root first, expanding outwards. It is perfect for finding the shortest path, such as the maze exit.

### Team & Project management
*ptsitova* was responsible for parsing the configuration file, writing the maze generation and solving algorithms, creating and applying the 42 logo, writing the output data (converted to the correct format) to the file and writing the Makefile together with the pyproject.toml for package generation and requirements.txt for good old pip.

*nkot* also worked on parsing, but of newly generated maze.txt file, which contains all the data required for the visual part of the project. Her primary focus was on the graphics and visual output, which consisted of rendering maze.txt file.

From the very start we have divided this project in two parts: back-end and front-end and we kept to this plan.
`Plan: select algorithm → implement generator → write tests → implement rendering.`
Obviously the plan evolved during development process. We both collaborated on overlapping tasks as well. For example, we wrote this README together. Even for the parts where only one of us was responsible, we still worked together through brainstorming sessions and our famous lunch discussions :)
