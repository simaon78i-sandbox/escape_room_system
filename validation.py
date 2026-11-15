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
    for room in data:
        if room["room_id"] == id_choice:
            return room
    raise ValueError("room does not exists! ")