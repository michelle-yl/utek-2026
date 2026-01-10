import typing
import heapq

def create_node(position, g, h, parent):
    return {
        'position': position,
        'g': g,
        'h': h,
        'f': g + h,
        'parent': parent
    }

def heuristic(current, goal):
    d = 0
    x1, y1, z1 = current
    x2, y2, z2 = goal
    return ((x1-x2)**2 + (y1-y2)**2 + (z1-z2)**2)**0.5

def get_valid_neighbours(grid, position):
    x, y = position
    rows, cols = len(grid), len(grid[0])

    possible_moves = [
        (x+1,y), (x-1,y),
        (x,y+1), (x,y-1)
    ]

    return [(nx,ny) for nx, ny in possible_moves
            if 0 <= nx < rows and 0 <= ny < cols
            and grid[nx,ny]
    ]

def g(position):
    global grid
    status = "" # we need to access the status of that coordinate in the grid
    if status == "normal":
        return 1
    elif status == "quarantine":
        return 1000
    else:
        return 1


def reconstruct_path(cameFrom, roomcoord): # tuple (x, y, x)
    total_path = roomcoord
    while roomcoord in cameFrom.keys():
        roomcoord = cameFrom[roomcoord]
        total_path.append(roomcoord)
    return total_path[::-1]

def A_Star(grid, start, goal): # A_star(hospital['hallway'], (1,2,0), (10,15,0))
    # 1. Initialize logic
    # We use a tuple for the heap: (f_score, h_score, position)
    # This ensures Python sorts by lowest F score automatically.
    cur_loc = start
    cameFrom = {}
    while cur_loc != goal:
        moves = get_valid_neighbours(grid, cur_loc)
        best_move = move[0]
        best_score = float('inf')
        for move in moves:
            f_score = heuristic(move, goal) # + g(move)
            if f_score < best_score:
                best_score = f_score
                best_move = move
        cameFrom[best_move] = cur_loc
        cur_loc = best_move
        
    return reconstruct_path(cameFrom, goal)

    # start_h = heuristic(start, goal)
    # start_f = 0 + start_h

    
    # # The Priority Queue (Open Set)
    # openSet = [] 
    # heapq.heappush(openSet, (start_f, start_h, start))
    
    # # Dictionaries to store node data (replaces your create_node dict)
    # cameFrom = {}  
    # gScore = {start: 0}
    # fScore = {start: start_f}
    
    # # Set to keep track of what is in the openSet for fast lookups
    # openSetHash = {start}

    # while openSet:
    #     # 2. Get the node with the lowest F score (O(1) operation)
    #     current_f, current_h, current = heapq.heappop(openSet)
    #     openSetHash.remove(current)

    #     # 3. Check Goal
    #     if current == goal:
    #         return reconstruct_path(cameFrom, current)

    #     # 4. Explore Neighbors
    #     for neighbor in get_valid_neighbours(grid, current):
            
    #         # --- UTEK SUSTAINABILITY LOGIC START ---
    #         # Calculate cost: 1 for normal, 10 for quarantine/traffic
    #         # Note: grid is accessed as grid[y][x] or grid[x][y] depending on your parser
    #         # Here we assume grid[y][x] matching standard image coordinates
    #         nx, ny = neighbor
    #         cell_cost = 1
    #         if grid[ny][nx] == 2: # If "Quarantine Zone"
    #             cell_cost = 10    # Higher energy cost
    #         # --- SUSTAINABILITY LOGIC END ---

    #         tentative_gScore = gScore[current] + cell_cost

    #         # If this path to neighbor is better than any previous one, record it
    #         if tentative_gScore < gScore.get(neighbor, float('inf')):
    #             cameFrom[neighbor] = current
    #             gScore[neighbor] = tentative_gScore
    #             h_score = heuristic(neighbor, goal)
    #             fScore[neighbor] = tentative_gScore + h_score
                
    #             if neighbor not in openSetHash:
    #                 heapq.heappush(openSet, (fScore[neighbor], h_score, neighbor))
    #                 openSetHash.add(neighbor)

    return None