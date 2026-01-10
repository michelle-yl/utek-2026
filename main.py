import matplotlib.pyplot as plt
import matplotlib.patches as patches
from hallways import generate_floor  # your hospital generator

floors = 1  # number of floors
all_floors = []

for floor in range(floors):
    hospital, all_hallways = generate_floor(floor)
    all_floors.append(hospital)

    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_title(f'Hospital Floor {floor}')
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 80)
    ax.set_aspect('equal')

    # Draw each feature
    colors = {
        "hallway": "lightgray",
        "elevator": "orange",
        "supply": "brown",
        "patient_ward": "red",
        "waiting_room": "yellow",
        "operating_room": "green",
        "doctor_office": "blue",
        "lab": "purple",
        "xray": "cyan",
        "pharmacy": "pink",
        "storage": "darkgray"
    }

    for feature in hospital:
        for key in feature:
            (x, y, _), (w, h) = feature[key]
            color = colors.get(key, "white")
            rect = patches.Rectangle((x, y), w, h, linewidth=1, edgecolor='black', facecolor=color, alpha=0.6)
            ax.add_patch(rect)
            # optional: add label in the middle
            ax.text(x + w/2, y + h/2, key, ha='center', va='center', fontsize=6)

    plt.grid(True, linestyle='--', alpha=0.5)
    plt.savefig(f'hospital_floor_{floor+1}.png', dpi=150)
    plt.show()

# print(all_floors)
print(all_hallways)

