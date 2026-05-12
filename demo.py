from src.astar import find_path
import random


def print_grid(grid, path, start, goal):
    '''
    Converts grid and path into string, prints string row by row 

    Parameters: 
        grid:   int matrix representing weighted graph
        path:   list of tuples representing path
        start:  tuple representing starting node
        goal:   tuple representing ending node
    Return: 
        N/A
    '''
    path_set = set(path)

    for y in range(len(grid)):
        row = ""

        for x in range(len(grid[0])):
            pos = (x, y)

            if pos == start:
                row += "S "
            elif pos == goal:
                row += "G "
            elif grid[y][x] == -1:
                row += "# "
            elif pos in path_set:
                row += "* "
            else:
                row += ". "

        print(row)

def generate_grid(width, height):
    '''
    Generates an int matrix representing a weighted graph
    Parameters:
        width:  width of graph
        height: height of graph
    Return:
        grid:   int matrix repersenting weighted graph
    '''
    grid = []

    for y in range(height):
        row = []

        for x in range(width):

            #populate unnavigable tiles randomly, chance is hardcoded at 20%
            if random.random() < 0.2:
                row.append(-1)
            else:
                row.append(1)

        grid.append(row)

    return grid 


if __name__ == "__main__":
    start = (0, 0)
    goal = (9, 9)

    grid = generate_grid(10, 10)

    #start tile and end tile should both be navigable
    grid[start[1]][start[0]] = 1
    grid[goal[1]][goal[0]] = 1

    path = find_path(grid, start, goal)

    print("Path:")
    print(path)
    print()

    print("Grid:")
    print_grid(grid, path, start, goal)