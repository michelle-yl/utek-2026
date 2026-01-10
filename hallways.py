import random

xsize = 100
hall_inc = int(xsize / 5)
ysize = 80
    
hallways = [(20, 0, 0), (40, 0, 0), (60, 0, 0), (80, 0, 0), (0, 30, 0), (0, 60, 0)]

def generate_floor(floor=0):
    xsize = 100
    hall_inc = int(xsize / 5)
    ysize = 80

    hospital = [
        {"hallway": ((hall_inc, 0), (1, 90))},
        {"hallway": ((hall_inc*2, 0), (1, 90))},
        {"hallway": ((hall_inc*3, 0), (1, 90))},
        {"hallway": ((hall_inc*4, 0), (1, 90))},
        {"hallway": ((0, 30), (100, 1))},
        {"hallway": ((0, 60), (100, 1))},
        {"elevator": ((50, 45), (2, 2))},
        {"supply": ((0, 0), (3, 3))}
    ]

    all_hallways = []
    for i in [20, 40, 60, 80]:
        for j in range(91):
            all_hallways.append((i,j,floor))
    for k in [30, 60]:
        for l in range(101):
            all_hallways.append((l,k,floor))

    # Add floor to all coordinates
    for feature in hospital:
        for key in feature:
            coord, size = feature[key]
            feature[key] = ((coord[0], coord[1], floor), size)

    room_types = {
        "patient_ward": (8, 6),
        "waiting_room": (10, 8),
        "operating_room": (6, 6),
        "doctor_office": (4, 4),
        "lab": (6, 6),
        "xray": (5, 5),
        "pharmacy": (5, 4),
        "storage": (3, 3)
    }

    required_rooms = ["patient_ward", "waiting_room", "operating_room", "lab"]

    # Initialize grid
    grid = [[0 for _ in range(ysize)] for _ in range(xsize)]

    def mark_space(coord, size):
        x, y, _ = coord
        w, h = size
        x = int(x)
        y = int(y)
        w = int(w)
        h = int(h)
        for i in range(x, min(x + w, xsize)):
            for j in range(y, min(y + h, ysize)):
                grid[i][j] = 1

    for feature in hospital:
        for key in feature:
            value = feature[key]
            mark_space(value[0], value[1])

    # Find empty rectangles
    empty_spaces = []
    visited = [[False for _ in range(ysize)] for _ in range(xsize)]

    for i in range(xsize):
        for j in range(ysize):
            if grid[i][j] == 0 and not visited[i][j]:
                w = 1
                h = 1

                # Expand width
                expand = True
                while expand:
                    if i + w >= xsize:
                        break
                    for jj in range(j, j + h):
                        if grid[i + w][jj] == 1 or visited[i + w][jj]:
                            expand = False
                            break
                    if expand:
                        w += 1

                # Expand height
                expand = True
                while expand:
                    if j + h >= ysize:
                        break
                    for ii in range(i, i + w):
                        if grid[ii][j + h] == 1 or visited[ii][j + h]:
                            expand = False
                            break
                    if expand:
                        h += 1

                # Mark visited
                for ii in range(i, i + w):
                    for jj in range(j, j + h):
                        visited[ii][jj] = True

                empty_spaces.append(((i, j), (w, h)))

    # Sort empty spaces by area descending (largest first)
    empty_spaces.sort(key=lambda x: x[1][0] * x[1][1], reverse=True)

    # Assign room types
    assigned_rooms = []

    # First assign required rooms to largest spaces
    for room_type in required_rooms:
        if empty_spaces:
            coord, size = empty_spaces.pop(0)
            assigned_rooms.append({room_type: ((coord[0], coord[1], floor), size)})
            mark_space((coord[0], coord[1], floor), size)

    # Fill remaining spaces randomly
    for coord, size in empty_spaces:
        w, h = size
        area = w * h
        if area >= 70:
            choice_list = ["patient_ward", "waiting_room", "lab"]
        elif area >= 25:
            choice_list = ["operating_room", "xray", "pharmacy", "lab"]
        else:
            choice_list = ["doctor_office", "storage", "pharmacy"]

        room_type = random.choice(choice_list)
        assigned_rooms.append({room_type: ((coord[0], coord[1], floor), size)})
        mark_space((coord[0], coord[1], floor), size)

    # Combine with original hospital features
    full_hospital = hospital + assigned_rooms

    return full_hospital, all_hallways
