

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

        add((0, 0, z_coord), ())

# 1 unit = 3m
hospital = [
    {
        "coord": (0, 0, 0),
        "size": (2, 3),
        "room": "patient"
    }
]

if __name__ == "__main__":
    hospital_data = 