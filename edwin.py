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

def gemini_score(paths, bot_states, room_states): 
    # paths = [[bot1, room1, [(x1, y1), (x2, y2), (x3, y3), ...]]
    #      [bot2, room2, [(x1, y1), (x2, y2), (x3, y3), ...]]
    #     ]
    
    # bot_states = {
    #     'bot1': {
    #         'cur_loc': (x, y, z),
    #         'load': ['syringe', 'syringes', 'masks', 'drugs'],
    #         'destination': (x, y, z),
    #         'status': 'free', # busy
    #     },
    #     'bot2': {
    #         "..."
    #     }
    # }

    # room_states = {
    #     'room1': {
    #         'loc': (x, y, z),
    #         'urgency': 'high', #low, medium
    #         'items_needed': ['syringe', 'masks', 'drugs']
    #     },
    #     'room2': {

    #     }
    # }



    response = client.models.generate_content(
        model="gemini-2.5-flash", contents = "Based on the following room states, bot states, and paths between each bot and room: \n"
        + "Bot States: \n"
        + str(bot_states)
        + "Room States: \n"
        + str(room_states)
        + "Paths: \n"
        + str(paths)
        + "\nAssign every bot to a room in a hospital. Give me these assignments in the form of a dictionary formatted as such: {'Bot Name': 'assigned room coordinate', 'Bot Name': 'assigned room coordinate', etc.}. "
        + "The coordinate is a 3 dimensional (x, y, z). I do not need to see any justification. I only want you to output the dictionary, EXACTLY as I stated."
    )
    print(response)
    return response

if __name__ == "__main__":
    bot_states = bot_states = {
    'bot1': {
        'cur_loc': (2, 5, 0),
        'load': ['syringe', 'masks'],
        'destination': (10, 3, 0),
        'status': 'busy'
    },
    'bot2': {
        'cur_loc': (0, 0, 0),
        'load': [],
        'destination': None,
        'status': 'free'
    },
    'bot3': {
        'cur_loc': (7, 2, 1),
        'load': ['drugs'],
        'destination': (1, 1, 0),
        'status': 'busy'
    },
    'bot4': {
        'cur_loc': (3, 9, 0),
        'load': ['masks', 'gloves', 'syringes'],
        'destination': (3, 3, 0),
        'status': 'busy'
    },
    'bot5': {
        'cur_loc': (11, 4, 2),
        'load': [],
        'destination': None,
        'status': 'free'
    }
}
    room_states = room_states = {
    'room1': {
        'loc': (4, 1, 0),
        'urgency': 'high',
        'items_needed': ['drugs', 'masks']
    },
    'room2': {
        'loc': (9, 3, 0),
        'urgency': 'medium',
        'items_needed': ['syringe']
    },
    'room3': {
        'loc': (1, 1, 0),
        'urgency': 'low',
        'items_needed': []
    },
    'room4': {
        'loc': (6, 7, 0),
        'urgency': 'high',
        'items_needed': ['syringes', 'gloves']
    },
    'room5': {
        'loc': (3, 10, 0),
        'urgency': 'medium',
        'items_needed': ['drugs', 'masks', 'syringe']
    }
}
    paths = [
    ['bot1', 'room1', [(2,5,0),(3,5,0),(4,5,0),(4,4,0),(4,3,0),(4,2,0),(4,1,0)]],
    ['bot1', 'room2', [(2,5,0),(3,5,0),(4,5,0),(5,5,0),(6,5,0),(7,5,0),(8,5,0),(9,5,0),
                       (9,4,0),(9,3,0)]],
    ['bot1', 'room3', [(2,5,0),(1,5,0),(1,4,0),(1,3,0),(1,2,0),(1,1,0)]],
    ['bot1', 'room4', [(2,5,0),(3,5,0),(4,5,0),(5,5,0),(6,5,0),(6,6,0),(6,7,0)]],
    ['bot1', 'room5', [(2,5,0),(3,5,0),(3,6,0),(3,7,0),(3,8,0),(3,9,0),(3,10,0)]],

    ['bot2', 'room1', [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(4,1,0)]],
    ['bot2', 'room2', [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(5,0,0),(6,0,0),
                       (7,0,0),(8,0,0),(9,0,0),(9,1,0),(9,2,0),(9,3,0)]],
    ['bot2', 'room3', [(0,0,0),(1,0,0),(1,1,0)]],
    ['bot2', 'room4', [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(4,0,0),(5,0,0),(6,0,0),
                       (6,1,0),(6,2,0),(6,3,0),(6,4,0),(6,5,0),(6,6,0),(6,7,0)]],
    ['bot2', 'room5', [(0,0,0),(1,0,0),(2,0,0),(3,0,0),(3,1,0),(3,2,0),(3,3,0),(3,4,0),
                       (3,5,0),(3,6,0),(3,7,0),(3,8,0),(3,9,0),(3,10,0)]],

    ['bot3', 'room1', [(7,2,1),(6,2,1),(5,2,1),(4,2,1),(4,2,0),(4,1,0)]],
    ['bot3', 'room2', [(7,2,1),(8,2,1),(9,2,1),(9,2,0),(9,3,0)]],
    ['bot3', 'room3', [(7,2,1),(6,2,1),(5,2,1),(4,2,1),(3,2,1),(2,2,1),(1,2,1),(1,2,0),(1,1,0)]],
    ['bot3', 'room4', [(7,2,1),(7,3,1),(7,4,1),(7,5,1),(7,6,1),(7,7,1),(6,7,1),(6,7,0)]],
    ['bot3', 'room5', [(7,2,1),(7,3,1),(7,4,1),(7,5,1),(7,6,1),(7,7,1),(7,8,1),(7,9,1),
                       (7,10,1),(6,10,1),(5,10,1),(4,10,1),(3,10,1),(3,10,0)]],

    ['bot4', 'room1', [(3,9,0),(3,8,0),(3,7,0),(3,6,0),(3,5,0),(3,4,0),(3,3,0),(3,2,0),(3,1,0),(4,1,0)]],
    ['bot4', 'room2', [(3,9,0),(3,8,0),(3,7,0),(3,6,0),(3,5,0),(4,5,0),(5,5,0),(6,5,0),
                       (7,5,0),(8,5,0),(9,5,0),(9,4,0),(9,3,0)]],
    ['bot4', 'room3', [(3,9,0),(3,8,0),(3,7,0),(3,6,0),(3,5,0),(3,4,0),(3,3,0),(3,2,0),(3,1,0),(3,1,0),(2,1,0),(1,1,0)]],
    ['bot4', 'room4', [(3,9,0),(4,9,0),(5,9,0),(6,9,0),(6,8,0),(6,7,0)]],
    ['bot4', 'room5', [(3,9,0),(3,10,0)]],

    ['bot5', 'room1', [(11,4,2),(10,4,2),(9,4,2),(8,4,2),(7,4,2),(6,4,2),(5,4,2),(4,4,2),(4,4,1),(4,1,0)]],
    ['bot5', 'room2', [(11,4,2),(10,4,2),(9,4,2),(9,4,1),(9,3,0)]],
    ['bot5', 'room3', [(11,4,2),(10,4,2),(9,4,2),(8,4,2),(7,4,2),(6,4,2),(5,4,2),(4,4,2),
                       (3,4,2),(2,4,2),(1,4,2),(1,4,1),(1,1,0)]],
    ['bot5', 'room4', [(11,4,2),(11,5,2),(11,6,2),(11,7,2),(10,7,2),(9,7,2),(8,7,2),(7,7,2),
                       (6,7,2),(6,7,1),(6,7,0)]],
    ['bot5', 'room5', [(11,4,2),(10,4,2),(9,4,2),(8,4,2),(7,4,2),(6,4,2),(5,4,2),(4,4,2),
                       (3,4,2),(3,10,2),(3,10,1),(3,10,0)]],
]
    gemini_score(paths, bot_states, room_states)


