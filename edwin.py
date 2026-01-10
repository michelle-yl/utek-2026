# bot optimization
# assumptions:
# - bot can carry up to 10 items
# - bots have 500 energy units
# - travelling one node costs 1 energy unit

import carinthia as cp

from google import genai

client = genai.Client(api_key="AIzaSyDCam7AvcrjEY50_uRIkK5mpqUE-tjbg9Q")

# response = client.models.generate_content(
#     model="gemini-2.5-flash", contents="Explain how AI works in a few words"
# )
# print(response.text)


def roomscore(room, bot):

    score = 0

def generate_all_paths(room_map, bot_map, grid):
    res = []
    for room in room_map.keys():
        for bot in bot_map.keys():
            path = cp.A_Star(grid, room_map[room], bot_map[bot])
            res.append([bot, room, path])
    return res

def gemini_score(room_map, bot_map, grid, bot_states, room_states): # --> Tuple(Bot, Room)
    paths = generate_all_paths(room_map, bot_map, grid)
    bot_states = {
        'bot1': {
            'cur_loc': (x, y, z)
            'load': ['syringe', 'syringes', 'masks', 'drugs']
            'destination': (x, y, z)
            'status': 'free'
            }
    }





    situation = input("What is the situation?: ")
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents = "Based on the A* algorithm and the situation: "
        + str(situation)
        + ". Assign every robot to a room in a hospital. Only return a dictionary in the format {'Bot number': 'room type', 'Room': coordinate}. "
        + "The room type can be selected from: ICU, ER, Rehab, Imaging, NICU, PICU, and Wards. The coordinate is a 3 dimensionalL (x, y, z)."
    )
    print(response)

gemini_score()