this honestly might just look better as a .txt im ngl
# 1. Background 
The majority time so far has just been researching workflow and environment. The logistics of this implementation are a lot meatier than the actual algorithm itself, which I don't think is particularly heavy.   
^uhh alright well i guess that was wrong, the logistics were muuuchh heavier than i anticipated. i think im around it though. writing this devblog has made me feel very focused and intentioned in my workflow.
also sorry if this is ugly as an actual MD file, im not super good at presentation. i promise this is pretty in the editor.


So, succintly, here are my goals: 

## A. Create a Utility Module with dual-capability
Considering this is an assignment including a video demonstration of the algorithm, I will need to both develop some sort of visual front-end and independence while also being importable into a built Unity project via IronPython. IronPython uses the .NET framework and supports at the very least the defauly Python library and heapq. This should suit my environment just fine.

## B. Implement/Define Astar
A* is a pathfinding or graph searching algorithm for a weighted graph. A* finds the most efficienct (effiency defined as min(sum(weights))) path from starting tile A and ending tile B. It does this by maintaining a priority queue (hereon referred to as "Open"). Each tile in "Open" is assigned a value based on it's respective f(n). In each iteration, A* selects the tile from "Open" with the lowest f(n) value, examines its adjacent nodes (neighbors), and reconstructs paths when a more efficient path is found.


A* is similar to the greedy best-first search approach defined as:
- f(n) = h(n)

For a graph-based implementation, this heuristic is the taxicab/manhattan distance between two points, defined as:
- h(n) = |x1 - x2| + |y1 - y2|

or simply the sum of absolute value of the difference between respective coordinates in the tuple.

What separates A* from greedy here is that its f(n) has a second parameter, g(n)
- f(n) = h(n) + g(n)

g(n) is defined recursively as the sum total of weights of all previously traversed nodes.
- g(n) = cost(1) + cost(2) + ... cost(n)

Finally, the actual algorithm. From a high level, it looks like this: 

1. Initialization:  
a. Create two lists, one "Open" and one "Closed".   
b. Place node(start) into "Open".
c. Set g(start) = 0  

2. Outer Loop:  
a. Select node(x) from "Open" with the lowest f(n)  
b. Move node(x) to "Closed"  
c. If node(x) = node(end), then terminate and return path  
d. Else, investigate adjacent nodes  
e. Inner Loop: For all adjacent nodes (neighbors),   
    i. If neighbor is in "Closed", skip  
    ii. Else, compute potential cost of reaching neighbor  
        -g'(neighbor) = g(x) + cost(neighbor)  
    iii. If neighbor is not in "Open"  
        α. Compute h(neighbor)
        β. Compute f(neighbor)
        γ. Add neighbor to "Open" 
        δ. Set praent(neighbor) = current 
        ε. Set g(neighbor) =g`(neighbor)  
    iv. Else, if neighbor is in "Open" && g'(neighbor) < g(neighbor)  
        α. Update parent(neighbor) = x  
        β. Update g(neighbor) = g'(n)  
        γ. Update f(neighbor)  
    




## C. Understand Unity's tile system and parameters
As I understand it, Unity's default grid object has accessor methods that returns coordinates of tiles as tuples (x, y) and boolean navigability flags. I will likely have to write an elementary version of this grid and tile one to many class relationship for my module to stand on its own, which should be simple enough. I will not likely be creating a UML or similar documentation, as this program will be small scale and inuitive enough. I will likely parameterize the module as following: 
- unsigned int tuple start (x1, y1)
- unsigned int tuple end (x2, y2)
- grid (wrapper class for what is a signed int matrix representing walkable and unwalkable tiles and associated weight)
- return an ordered list of tuples representing tiles to cross 


# 2. Create a user-facing front-end
This shouldn't be too bad, for this implementation I'll write a demo file that generates grids randomly, calls find_path in main, and prints the grid to the console with this legend: 
- S = Start
- . = navigable tile 
- # = unnavigable tile 
- * = tile present in path

# 3. Implementation Details
I keep doing this thing where I just want to work with the standard python library and avoid imported data structures cuz im like "i can just implement queue logic manually" because i dont want to learn how their implementation works and its dumb its a waste of time every time, so yeah i ended up learning how to use heapq.  

I tried very hard to keep the step by step algorithm detailed in this outline explicitly mentioned and referenced in my implementation but it was weird to do the things i wanted to do required the Open "list" heap to do membership checking (if x in y) and i was having a ton of issues doing that with the heap so its now also a set! 

i used a dictionary to implement g(n) just for ease of use 
i know calling it "family_tree" is misleading but tbh its a collection (dictionary) of parents, how could i not. 
