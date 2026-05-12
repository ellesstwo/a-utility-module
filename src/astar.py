import heapq

def heuristic(point_a, point_b):
    '''
    returns manhattan distance between two points
    h(n) = |x1 - x2| + |y1 - y2|
    
    '''
    return abs(point_a[0] - point_b[0]) + abs (point_a[1] - point_b[1])


def get_neighbors(pos, grid):
    '''
    returns a list of tuples representing valid accessible neighbors

    Parameters: 
        pos:        current position as a tuple 
        grid:       int matrix representing weighted graph
    Return:
        neighbors:  list of tuples representing accessible neighbors
    '''

    x, y = pos
    neighbors = []

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy

        #if neighbor is in grid
        if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]):
            #if neighbor is navigable
            if grid[ny][nx] != -1:
                neighbors.append((nx, ny))

    return neighbors


def reconstruct_path(family_tree, current):
    '''
    reconstructs path when goal node is reached
    Parameters: 
        family_tree:    a dictionary of parents (get it?)
        current:        goal node
    Return:
        path:           final path as a list of tuples

    '''
    path = [current]

    while current in family_tree:
        current = family_tree[current]
        path.append(current)
    
    #path is built backwards
    path.reverse()
    return path

def find_path(grid, start, goal):
    '''
    The actual algorithm; steps outlined in DEVELOPERBLOG.md will be annotated

    Parameters:
        grid:   2d matrix representing a weighted graph (-1 is unnavigable)
        start:  tuple representing starting node
        goal:   tuple representing end node
    Return:
        path:   final path as a list of tuples
    '''

    #===================== 1. Initialization ==================#
    #a. Create two lists, one "Open" and one "Closed". 
    open_heap = []
    open_set = set()
    closed_list = set()

    #b. Place node(start) into "Open".
    heapq.heappush(open_heap, (0, start))
    open_set.add(start)

    family_tree = {} #dictionary of parents (get it?)

    #c. Set g(start) = 0  
    g = {start: 0} 

    #====================== 2. Outer loop ====================#

    while open_heap:
        #a. Select node(x) from "Open" with the lowest f(n)
        _, current = heapq.heappop(open_heap)

        #b. Move node(x) to "Closed"
        if current not in open_set:
            continue

        open_set.remove(current)
        closed_list.add(current)
        
        #c. If node(x) = node(end), then terminate and return path  
        if current == goal:
            return reconstruct_path(family_tree, current)
        
        #d. Else, investigate adjacent nodes
        #e. Inner Loop: For all adjacent nodes (neighbors)
        for neighbor in get_neighbors(current, grid):

            #i. If neighbor is in "Closed", skip  
            if neighbor in closed_list: continue

            #ii. Else, compute potential cost of reaching neighbor  
            g_ = g[current] + grid[neighbor[1]][neighbor[0]]

            #iii. If neighbor is not in "Open" 
            if neighbor not in open_set:
                #α. Compute h(neighbor)
                h = heuristic(neighbor, goal)

                #β. Compute f(neighbor)
                f = g_ + h
                #γ. Add neighbor to "Open" 
                heapq.heappush(open_heap, (f, neighbor))
                open_set.add(neighbor)

                #δ. Set praent(neighbor) = current
                family_tree[neighbor] = current

                #ε. Set g(neighbor) =g`(neighbor)  
                g[neighbor] = g_


            #iv. Else, if neighbor is in "Open" && g'(neighbor) < g(neighbor)  
            elif neighbor not in g or g_ < g[neighbor]:
                #α. Update parent(neighbor) = x  
                family_tree[neighbor] = current

                #β. Update g(neighbor) = g'(n)  
                g[neighbor] = g_

                #γ. Update f(neighbor)  
                f = g_ + heuristic(neighbor, goal)

                heapq.heappush(open_heap, (f, neighbor))
                open_set.add(neighbor)

    #failsafe in case no path is found
    return []