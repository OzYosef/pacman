# Pac-Man Search Algorithms
This project is part of an academic assignment from the UC Berkeley AI framework.  
It implements classic search algorithms for pathfinding in the Pac-Man environment.

## Implemented Algorithms
- DFS (Depth-First Search)**
- BFS (Breadth-First Search)**
- UCS (Uniform Cost Search)**
- A* (A Star Search)

## Requirements
- Python 3.8 or higher

## Usage
The project is run through the `pacman.py` file with a set of command-line flags.

### Main Flags
-l (layout) → Choose the maze/map  
  - Examples: `tinyMaze`, `mediumMaze`, `bigMaze`  
-p (agent) → Choose the Pac-Man agent  
  - Common choice: `SearchAgent` 
-a (agent arguments) → Provide additional arguments to the agent  
  - Example: `fn=dfs` selects DFS as the search algorithm  
-z (zoom) → Set zoom factor for visualization  
  - Example: `-z .5` to speed up Pac-Man  

### Example Commands

- Solve a small maze with DFS:
	python pacman.py -l tinyMaze -p SearchAgent -a fn=dfs
- Solve a medium maze with BFS:
	python pacman.py -l mediumMaze -p SearchAgent -a fn=bfs
- Solve a medium maze with UCS:
	python pacman.py -l mediumMaze -p SearchAgent -a fn=ucs
- Solve a large maze with A*:
	python pacman.py -l bigMaze -z .5 -p SearchAgent -a fn=astar
	