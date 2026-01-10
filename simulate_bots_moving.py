import edwin as ed
import carinthia as ca


def simulate_bots_moving(hospital, bot_states, grid, bot_speed=1):

    bot_states = {
        'bot1': {
            'cur_loc': (0, 80, 0),
            'load': [],
            'destination': (0, 100, 0),
            'status': 'free', 
        },
        'bot2': {
            'cur_loc': (0, 80, 0),
            'load': [],
            'destination': (0, 100, 0),
            'status': 'free',
        },
        'bot3': {
            'cur_loc': (0, 80, 0),
            'load': [],
            'destination': (0, 100, 0),
            'status': 'free',
        }
    }
    in = ""
    while in != "done":
        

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