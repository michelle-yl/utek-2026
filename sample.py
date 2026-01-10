"""
Hospital Layout with Soft Room Clustering
-----------------------------------------
- Same-type rooms placed near each other
- Still randomized
- Elevators fixed
- Simple hallways
- No zoning complexity
"""

import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ============================================================
# 1. CONSTANTS
# ============================================================

HOSPITAL_SIZE = {"x": 70, "y": 60, "z": 5}

ROOM_SIZES = {
    "ER": (10, 8, 1),
    "OR": (8, 8, 1),
    "ICU": (7, 8, 1),
    "WAITING": (16, 12, 1),
    "SUPPLY": (5, 5, 1),
    "PHARMACY": (8, 6, 1),
    "ELEVATOR": (4, 4, 1)
}

ROOM_COUNTS = {
    "ER": 2,
    "OR": 6,
    "ICU": 8,
    "WAITING": 1,
    "SUPPLY": 6,
    "PHARMACY": 1
}

ELEVATOR_ORIGIN = (33, 28)
MAX_ATTEMPTS = 600
CLUSTER_RADIUS = 12  # controls how tightly rooms group

# ============================================================
# 2. COLORS
# ============================================================

ROOM_COLORS = {
    "ER": "#d73027",
    "OR": "#4575b4",
    "ICU": "#1a9850",
    "WAITING": "#fee08b",
    "SUPPLY": "#91bfdb",
    "PHARMACY": "#984ea3",
    "ELEVATOR": "#000000",
    "HALLWAY": "#cccccc"
}

# ============================================================
# 3. HELPERS
# ============================================================

def room_cells(origin, size):
    ox, oy, oz = origin
    w, d, h = size
    return {(x, y, z)
            for x in range(ox, ox + w)
            for y in range(oy, oy + d)
            for z in range(oz, oz + h)}


def collides(cells, occupied):
    return not cells.isdisjoint(occupied)


def center_of(origin, size):
    ox, oy, oz = origin
    w, d, _ = size
    return (ox + w // 2, oy + d // 2, oz)

# ============================================================
# 4. LAYOUT GENERATION WITH CLUSTERING
# ============================================================

def generate_clustered_hospital(seed=None):
    if seed is not None:
        random.seed(seed)

    hospital = {room: [] for room in ROOM_COUNTS}
    hospital["ELEVATOR"] = []
    hospital["HALLWAY"] = []

    occupied = set()

    # Elevator shaft
    ex, ey = ELEVATOR_ORIGIN
    for z in range(HOSPITAL_SIZE["z"]):
        origin = (ex, ey, z)
        hospital["ELEVATOR"].append(origin)
        occupied |= room_cells(origin, ROOM_SIZES["ELEVATOR"])

    # Generate cluster centers per floor per room type
    cluster_centers = {}
    for z in range(HOSPITAL_SIZE["z"]):
        for room in ROOM_COUNTS:
            cx = random.randint(0, HOSPITAL_SIZE["x"] - 1)
            cy = random.randint(0, HOSPITAL_SIZE["y"] - 1)
            cluster_centers[(room, z)] = (cx, cy)

    # Place rooms
    for z in range(HOSPITAL_SIZE["z"]):
        for room, count in ROOM_COUNTS.items():
            size = ROOM_SIZES[room]
            cx, cy = cluster_centers[(room, z)]

            for _ in range(count):
                placed = False

                for _ in range(MAX_ATTEMPTS):
                    x = int(random.gauss(cx, CLUSTER_RADIUS))
                    y = int(random.gauss(cy, CLUSTER_RADIUS))

                    x = max(0, min(x, HOSPITAL_SIZE["x"] - size[0]))
                    y = max(0, min(y, HOSPITAL_SIZE["y"] - size[1]))

                    origin = (x, y, z)
                    cells = room_cells(origin, size)

                    if not collides(cells, occupied):
                        hospital[room].append(origin)
                        occupied |= cells
                        placed = True
                        break

                if not placed:
                    raise RuntimeError(f"Failed placing {room} on floor {z}")

    return hospital

# ============================================================
# 5. SIMPLE HALLWAYS
# ============================================================

def generate_hallways(hospital):
    hallway_cells = set()

    for z in range(HOSPITAL_SIZE["z"]):
        elevator_center = center_of(
            hospital["ELEVATOR"][z],
            ROOM_SIZES["ELEVATOR"]
        )

        for room, origins in hospital.items():
            if room in ("ELEVATOR", "HALLWAY"):
                continue

            for origin in origins:
                if origin[2] != z:
                    continue

                cx, cy, _ = center_of(origin, ROOM_SIZES[room])
                ex, ey, _ = elevator_center

                for x in range(min(cx, ex), max(cx, ex) + 1):
                    hallway_cells.add((x, cy, z))
                for y in range(min(cy, ey), max(cy, ey) + 1):
                    hallway_cells.add((ex, y, z))

    hospital["HALLWAY"] = list(hallway_cells)
    return hospital

# ============================================================
# 6. VISUALIZATION
# ============================================================

def build_floor_grid(hospital, floor):
    grid = np.full((HOSPITAL_SIZE["y"], HOSPITAL_SIZE["x"]), "EMPTY", dtype=object)

    for room, origins in hospital.items():
        if room == "HALLWAY":
            for x, y, z in origins:
                if z == floor:
                    grid[y, x] = "HALLWAY"
            continue

        w, d, _ = ROOM_SIZES[room]
        for ox, oy, oz in origins:
            if oz != floor:
                continue
            for x in range(ox, ox + w):
                for y in range(oy, oy + d):
                    grid[y, x] = room

    return grid


def plot_floor(hospital, floor):
    grid = build_floor_grid(hospital, floor)
    fig, ax = plt.subplots(figsize=(10, 9))

    for room, color in ROOM_COLORS.items():
        mask = (grid == room)
        ax.imshow(
            mask,
            cmap=plt.matplotlib.colors.ListedColormap([color]),
            alpha=mask.astype(float)
        )

    ax.set_title(f"Hospital Floor {floor}")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.invert_yaxis()

    legend = [Patch(color=c, label=r) for r, c in ROOM_COLORS.items()]
    ax.legend(handles=legend, bbox_to_anchor=(1.05, 1), loc="upper left")

    plt.tight_layout()
    plt.show()


def plot_all_floors(hospital):
    for z in range(HOSPITAL_SIZE["z"]):
        plot_floor(hospital, z)

# ============================================================
# 7. RUN
# ============================================================

if __name__ == "__main__":
    hospital = generate_clustered_hospital(seed=42)
    hospital = generate_hallways(hospital)
    plot_all_floors(hospital)
