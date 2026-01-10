def heuristic(current, goal):
    d = 0
    for i in range(len(current)):
        d += (current[i] - goal[i])**2
    return d**0.5


# def reconstruct_path(cameFrom, current):
#     total_path = current
#     while current in 

print(heuristic((5,4,3),(4,5,6)))