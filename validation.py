import datetime

"""
validations for rooms
"""

CURRENT_DATE = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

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

def validate_name(name):
    if not name:
        raise ValueError("name cannot be empty! ")
"""
validations for invitations
"""

def validate_booking_details(user_input):
    try:
        name,date,time,num_plyers = user_input.split(",")
        validate_name(name)
        validate_date_format(date,time)
        validate_num_vals(num_plyers)
        validate_num_legal(num_plyers)
        validate_start_legal(time)
    except ValueError as e:
        raise ValueError(e)

def validate_date_format(date,time):
    year,month,day,hour,minutes = ""
    try:
        year,month,day= date.split("-")
        hour,minutes = time.split(":")
    except ValueError:
        raise ValueError("invalid date format! ")
    is_past = False
    cure_date,cur_time = CURRENT_DATE.split()
    cur_year,cur_month,cur_day = cure_date.split("-")
    if year<cur_year or month<cur_month or day <cur_day:
        is_past = True
    hour,minutes = time.split(":")
    cur_hour,cur_minute = cur_time.split(":")
    if not is_past and (hour<cur_hour or minutes<cur_minute):
        is_past = True
    if is_past:
        raise ValueError("cannot book in the past! ")

def validate_num_legal(num_plyers):
        ...

def validate_start_legal(time):
    ...