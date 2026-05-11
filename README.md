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

To install dependencies and run the program, execute these commands:
```bash
make install
make run
```
The terminal window will clear, and the maze will be generated along with a menu explaining how to interact with it.

Close the program by clicking Exit, pressing the ESC key, or closing any window.

Menu Options:

	Regenerate:	Generate the maze again, with a new layout if no seed was provided.
	Color:		Cycle through 5 colors for the maze walls.
	Path:		Display a path from the start point to the end point of the maze.
	Exit:		Close the program.

### Building the package
Use make build to create a mazegen package that can be installed via pip.

Ensure the build module is installed with:
```bash
pip install build
```
The standalone maze does not use any configuration: simply supply the arguments when initializing it.

## Resources
Like most projects, we relied on resources such as GeeksforGeeks, W3Schools, and AI assistance (Mistral by *ptsitova* and Copilot by *nkot*). We also learned a great deal from discussions with our peers and by evaluating the A-Maze-ing project multiple times. Special thanks to *vvissche*, *sde-koni*, *mswietli*, *ekramer*, and others.

While working on the backend, *ptsitova* dove deep into Wikipedia, exploring graph theory concepts—vertices, edges, and the many maze generation algorithms (there are so many!).
- [Graph theory](https://en.wikipedia.org/wiki/Graph_theory)
- [Maze generation algorithm](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
- [Depth-first search algorithm](https://en.wikipedia.org/wiki/Depth-first_search)

*nkot* focused on the visual aspects of the project, deepening her understanding of dataclasses and how to use them to store data effectively.
- [dataclasses](https://www.geeksforgeeks.org/python/data-classes-in-python-an-introduction/)

## Additional Info

### Maze generation algorithm and maze solving algorithm
Two algorithms are central to this project: Depth-First Search (DFS) and Breadth-First Search (BFS).

	- DFS traverses branches of a graph fully before returning to the root. It is ideal for creating long, random branches, such as those in maze generation. It was chosen because it is simple in its implementation, easy to modify and can be also used as a maze solver for perfect mazes.

	- BFS traverses the nodes closest to the root first, expanding outwards. It is perfect for finding the shortest path, such as the maze exit.

### Team & Project management
*ptsitova* was responsible for parsing the configuration file, writing the maze generation and solving algorithms, creating and applying the 42 logo, writing the output data (converted to the correct format) to the file.

*nkot* also worked on parsing, but of newly generated maze.txt file, which contains all the data required for the visual part of the project. Her primary focus was on the graphics and visual output, which consisted of rendering maze.txt file.

From the very start we have divided this project in two parts: back-end and front-end and we kept to this plan.
`Plan: select algorithm → implement generator → write tests → implement rendering.`
Obviously the plan evolved during development process. We both collaborated on overlapping tasks as well. For example, we wrote this README together. Even for the parts where only one of us was responsible, we still worked together through brainstorming sessions and our famous lunch discussions :)
