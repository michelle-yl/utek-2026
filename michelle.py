

def generate_hospital(floors=5, beds=32, floor_height=2):
    hospital = []
    h = floor_height

    def add(coord, size, room):
        hospital.append({
            "coord": coord,
            "size": size,
            "room": room
        })

    

# 1 unit = 3m
hospital = [
    {
        "coord": (0, 0, 0),
        "size": (2, 3),
        "room": "patient"
    }
]