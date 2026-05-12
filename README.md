# A* Pathfinding Utility Module 

Python implementation of A* pathfinding algorithm  
Intended to be used over an int matrix representing  
A weighted graph. Returns path as a list of tuples

---

# Features

- A* pathfinding implementation
- Weighted graph traversal
- Heuristic = manhattan distance
- Randomized grid generation demo
- Visualizes path via printing to console
- Returns final path as a list of tuples

---

# File Hierarchy

root/  
|  
|-- src/  
|***|-- astar.py  
|  
|-- demo.py  
|-- README.md  
|-- DEVLOG.md  

---

# Requirements

- Python 3.0 or further
- Standard library
    - heapq
    - random

---


# Usage

Example:

```python
from src.astar import find_path

grid = [
    [1, 1, 1],
    [1, -1, 1],
    [1, 1, 1]
]

start = (0, 0)
goal = (2, 2)

path = find_path(grid, start, goal)

print(path)
```

Example output:

```python
[(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)]
```