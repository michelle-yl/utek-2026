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

def reconstruct_path(cameFrom, roomcoord): # tuple (x, y, x)
    total_path = roomcoord
    while roomcoord in cameFrom.keys():
        roomcoord = cameFrom[roomcoord]
        total_path.append(roomcoord)
    return total_path[::-1]

def A_Star(start, goal, h, d, neighbors):
    openSet = {start}
    cameFrom = {}

    gScore = {}
    gScore[start] = 0

    fScore = {}
    fScore[start] = h(start)

    while openSet:
        # This operation can occur in O(Log(N)) time if openSet is a min-heap or a priority queue
        current = min(openSet, key=lambda o: fScore.get(o, float('inf')))
        if current == goal:
            return reconstruct_path(cameFrom, current)

        openSet.remove(current)
        for neighbor in neighbors(current):
            # d(current,neighbor) is the weight of the edge from current to neighbor
            # tentative_gScore is the distance from start to the neighbor through current
            tentative_gScore = gScore.get(current, float('inf')) + d(current, neighbor)
            if tentative_gScore < gScore.get(neighbor, float('inf')):
                # This path to neighbor is better than any previous one. Record it!
                cameFrom[neighbor] = current
                gScore[neighbor] = tentative_gScore
                fScore[neighbor] = tentative_gScore + h(neighbor)
                if neighbor not in openSet:
                    openSet.add(neighbor)

    # Open set is empty but goal was never reached
    return None
