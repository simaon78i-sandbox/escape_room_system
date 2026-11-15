"""
validations for rooms
"""

def validate_room_id(id_choice,data):
    if not id_choice.startswith("R") or not\
    id_choice[1:].isdigit():
        raise ValueError("id in wrong format! ")
    try:
        return validate_id_exits(data,id_choice)
    except ValueError as e:
        raise ValueError(e)

def validate_id_exits(data,id_choice):
    try:
        room_idx = 0
        for room in data:
            if room["room_id"] == id_choice:
                return room,room_idx
            room_idx+=1
    except ValueError:
        raise ValueError("room does not exists! ")

def validate_room_details(room_details):
    try:
        name,difficulty,duration,min_players,max_players,price_per_player\
             = room_details.split(",")
        validate_difficulty(difficulty)
        validate_num_vals(duration,min_players,max_players,price_per_player)
    except ValueError as e:
        raise ValueError(e)
    return room_details.split(",")

def validate_num_vals(*nums):
    try:
        for num in nums:
            int(num)
    except ValueError:
        raise ValueError("invalid format! ")
    if int(num)<=0:
        raise ValueError("amount of people and price must be positive! ")
    
def validate_difficulty(difficulty):
    if difficulty not in ["easy","medium","hard"]:
        raise ValueError("difficulty can be only easy/medium/hard! ")
    


