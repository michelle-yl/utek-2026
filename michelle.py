import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ============================================================
# CONSTANTS
# ============================================================

HOSPITAL_SIZE = {"x": 70, "y": 60, "z": 3}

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

BASE_CLUSTER_RADIUS = 18
MAX_ATTEMPTS = 800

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
# HELPERS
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

def clamp(v, lo, hi):
    return max(lo, min(v, hi))

def room_center(origin, size):
    ox, oy, oz = origin
    w, d, _ = size
    return (ox + w // 2, oy + d // 2, oz)

# ============================================================
# CLUSTERED ROOM GENERATION (ROBUST)
# ============================================================

def generate_clustered_hospital(seed=None):
    if seed is not None:
        random.seed(seed)

    hospital = {r: [] for r in ROOM_COUNTS}
    hospital["ELEVATOR"] = []
    hospital["HALLWAY"] = []

    occupied = set()

    # Elevator shaft
    ex, ey = ELEVATOR_ORIGIN
    for z in range(HOSPITAL_SIZE["z"]):
        origin = (ex, ey, z)
        hospital["ELEVATOR"].append(origin)
        occupied |= room_cells(origin, ROOM_SIZES["ELEVATOR"])

    # Place larger / denser rooms first
    room_order = sorted(
        ROOM_COUNTS.keys(),
        key=lambda r: ROOM_COUNTS[r] * ROOM_SIZES[r][0] * ROOM_SIZES[r][1],
        reverse=True
    )

    for z in range(HOSPITAL_SIZE["z"]):
        cluster_centers = {}

        for room in room_order:
            w, d, _ = ROOM_SIZES[room]
            cx = random.randint(0, HOSPITAL_SIZE["x"] - w)
            cy = random.randint(0, HOSPITAL_SIZE["y"] - d)
            cluster_centers[room] = (cx, cy)

        for room in room_order:
            w, d, _ = ROOM_SIZES[room]
            cx, cy = cluster_centers[room]

            for _ in range(ROOM_COUNTS[room]):
                placed = False

                for attempt in range(MAX_ATTEMPTS):
                    radius = BASE_CLUSTER_RADIUS
                    if attempt > MAX_ATTEMPTS // 2:
                        radius *= 2  # relax clustering if stuck

                    x = clamp(cx + random.randint(-radius, radius),
                              0, HOSPITAL_SIZE["x"] - w)
                    y = clamp(cy + random.randint(-radius, radius),
                              0, HOSPITAL_SIZE["y"] - d)

                    origin = (x, y, z)
                    cells = room_cells(origin, ROOM_SIZES[room])

                    if not collides(cells, occupied):
                        hospital[room].append(origin)
                        occupied |= cells
                        placed = True
                        break

                if not placed:
                    raise RuntimeError(
                        f"Failed to place {room} on floor {z} "
                        f"(space constraints too tight)"
                    )

    return hospital

# ============================================================
# TWO-ARTERY HALLWAYS (CLEAN)
# ============================================================

def generate_two_artery_hallways(hospital):
    hallway = set()

    for z in range(HOSPITAL_SIZE["z"]):
        ex, ey, _ = room_center(hospital["ELEVATOR"][z], ROOM_SIZES["ELEVATOR"])

        # Main arteries
        for x in range(HOSPITAL_SIZE["x"]):
            hallway.add((x, ey, z))

        for y in range(HOSPITAL_SIZE["y"]):
            hallway.add((ex, y, z))

        # Minimal connectors
        for room, origins in hospital.items():
            if room in ("ELEVATOR", "HALLWAY"):
                continue

            for ox, oy, oz in origins:
                if oz != z:
                    continue

                cx, cy, _ = room_center((ox, oy, oz), ROOM_SIZES[room])

                step = 1 if cx < ex else -1
                for x in range(cx, ex, step):
                    hallway.add((x, cy, z))

                step = 1 if cy < ey else -1
                for y in range(cy, ey, step):
                    hallway.add((ex, y, z))

    hospital["HALLWAY"] = sorted(hallway)
    return hospital

# ============================================================
# VISUALIZATION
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

def plot_all_floors(hospital):
    for z in range(HOSPITAL_SIZE["z"]):
        grid = build_floor_grid(hospital, z)
        fig, ax = plt.subplots(figsize=(10, 9))

        for room, color in ROOM_COLORS.items():
            mask = (grid == room)
            ax.imshow(mask,
                      cmap=plt.matplotlib.colors.ListedColormap([color]),
                      alpha=mask.astype(float))

        ax.set_title(f"Hospital Floor {z}")
        ax.invert_yaxis()
        ax.legend([Patch(color=c) for c in ROOM_COLORS.values()],
                  ROOM_COLORS.keys(),
                  bbox_to_anchor=(1.05, 1))
        plt.tight_layout()
        plt.show()

# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":
    hospital = generate_clustered_hospital()
    hospital = generate_two_artery_hallways(hospital)

    hallway_coords = hospital["HALLWAY"]  # ready for optimization
    # plot_all_floors(hospital)

    print(hospital)
