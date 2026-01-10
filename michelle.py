

HOSPITAL_SIZE = {
    "x": 100,   # width
    "y": 80,    # length
    "z": 5      # floors
}

# ============================================================
# 1. CONSTANTS
# ============================================================

# Room sizes: (width, length, height)
ROOM_SIZES = {
    "ER":        (12, 10, 1),
    "OR":        (10, 10, 1),
    "ICU":       (8, 10, 1),
    "WAITING":   (20, 15, 1),
    "SUPPLY":    (6, 6, 1),
    "PHARMACY":  (10, 8, 1),
    "ELEVATOR":  (4, 4, 1)   # single-floor footprint
}

# Room counts per floor
ROOM_COUNTS = {
    "ER": 2,
    "OR": 6,
    "ICU": 8,
    "WAITING": 1,
    "SUPPLY": 6,
    "PHARMACY": 1
}

# Fixed elevator shaft location (same x, y on every floor)
ELEVATOR_ORIGIN = (48, 38)  # centered-ish

# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def room_cells(origin, size):
    ox, oy, oz = origin
    w, d, h = size

    return {
        (x, y, z)
        for x in range(ox, ox + w)
        for y in range(oy, oy + d)
        for z in range(oz, oz + h)
    }


def in_bounds(cells):
    for x, y, z in cells:
        if not (
            0 <= x < HOSPITAL_SIZE["x"] and
            0 <= y < HOSPITAL_SIZE["y"] and
            0 <= z < HOSPITAL_SIZE["z"]
        ):
            return False
    return True


def collides(cells, occupied):
    return not cells.isdisjoint(occupied)

# ============================================================
# 3. MAIN LAYOUT GENERATOR
# ============================================================

def generate_hospital_layout():
    """
    Returns:
        dict: {room_type: [(x, y, z), ...]}
    """
    hospital = {}  # start empty

    for room in ROOM_COUNTS:
        hospital[room] = []

    # Add elevator key
    hospital["ELEVATOR"] = []

    occupied = set()

    # --------------------------------------------------------
    # Place elevator shaft first (same x, y on all floors)
    # --------------------------------------------------------
    ex, ey = ELEVATOR_ORIGIN
    ew, ed, _ = ROOM_SIZES["ELEVATOR"]

    for z in range(HOSPITAL_SIZE["z"]):
        origin = (ex, ey, z)
        cells = room_cells(origin, ROOM_SIZES["ELEVATOR"])

        if not in_bounds(cells):
            raise ValueError("Elevator out of bounds")

        hospital["ELEVATOR"].append(origin)
        occupied.update(cells)

    for z in range(HOSPITAL_SIZE["z"]):
        x = 0
        y = 0
        row_height = 0

        for room_type, count in ROOM_COUNTS.items():
            size = ROOM_SIZES[room_type]

            for _ in range(count):
                while True:
                    origin = (x, y, z)
                    cells = room_cells(origin, size)

                    if in_bounds(cells) and not collides(cells, occupied):
                        hospital[room_type].append(origin)
                        occupied.update(cells)

                        row_height = max(row_height, size[1])
                        x += size[0]
                        break

                    # Move to next row
                    x = 0
                    y += row_height
                    row_height = 0

                    if y >= HOSPITAL_SIZE["y"]:
                        raise ValueError(
                            f"Not enough space on floor {z} "
                            f"for room type '{room_type}'"
                        )

    return hospital

# ============================================================
# 4. RUN SCRIPT
# ============================================================

if __name__ == "__main__":
    hospital = generate_hospital_layout()

    print("Generated Hospital Layout:\n")

    for room_type, origins in hospital.items():
        print(f"{room_type} ({len(origins)}):")
        for origin in origins:
            print("  ", origin)
        print()
    
###################################################

def generate_hospital(hospital_data):
    hospital = []
    h = floor_height


    def add(coord, size, room):
        hospital.append({
            "coord": coord,
            "size": size,
            "room": room
        })

    for z in range(1,floors+1):
        z_coord = z*h

        add((0, 0, z_coord), (1, 1), "elevator")
        add((0, 2, z_coord), (1, 1), "elevator")
        add((0, 4, z_coord), (1, 1), "elevator")
        add((0, 6, z_coord), (1, 1), "stairs")
        add((0, 8, z_coord), (4, 3), "nurse_station")
        add((0, 13, z_coord), (2, 2), "utility")




# 1 unit = 3m
hospital = [
    {
        "coord": (0, 0, 0),
        "size": (2, 3),
        "room": "patient"
    }
]

if __name__ == "__main__":

hospital_size = (100, 80, 5)
floor_height = 2
elevator_coord = (0, 0, 0)
stair_coord = (5, 5, 0)

hospital_data = [
    floor_height,
    elevator_coord,
    stair_coord
]