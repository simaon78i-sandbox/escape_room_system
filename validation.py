import datetime
import storage

"""
validations for rooms
"""

CURRENT_DATE = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

def validate_room_id(id_choice,rooms):
    if not id_choice.startswith("R") or not\
    id_choice[1:].isdigit():
        raise ValueError("id in wrong format! ")
    try:
        return validate_id_exits(rooms,id_choice)
    except ValueError as e:
        raise ValueError(e)

def validate_id_exits(rooms,id_choice):
    room_idx = 0
    for room in rooms:
        if room["room_id"] == id_choice:
            return room,room_idx
        room_idx+=1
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
validations for bookings
"""

def validate_booking_details(room_id,user_input):
    try:
        rooms = storage.fetch_rooms_from_json()
        name,date,time,num_plyers = user_input.split(",")
    except ValueError:
        raise ValueError("wrong format! ")
    try:
        validate_name(name)
        validate_date_format(date,time)
        validate_room_legal(rooms,room_id)
        validate_num_vals(num_plyers)
        validate_num_legal(rooms,room_id,num_plyers)
        validate_start_legal(rooms,room_id,date,time)
        validate_activity_hours(rooms,time,room_id)
        return name,date,time,num_plyers
    except ValueError as e:
        raise ValueError(e)

def validate_activity_hours(rooms,time,room_id):
    try:
        room,room_idx = validate_room_id(room_id,rooms)
        hour,minutes = time.split(":")
        duration = room["duration"]/60
        numeric_minutes = int(minutes)/60
        numeric_hour = int(hour)+numeric_minutes+duration
    except ValueError:
        raise ValueError("time in wrong format! ")
    if int(hour) <10 or numeric_hour>22:
          raise ValueError("the escape room is available only between 10:00-22:00! ")

def validate_room_legal(rooms,room_id):
    room,room_idx = validate_room_id(room_id,rooms)
    if not room["is_active"]:
        raise ValueError("room is not active! ")

def validate_date_format(date,time):
    year,month,day,hour,minutes = "","","","",""
    try:
        year,month,day= date.split("-")
        hour,minutes = time.split(":")
    except ValueError:
        raise ValueError("invalid date format! ")
    not_valid_february = (month=="02" and int(year) % 4 ==0 and day>"29")\
        or (month == "02" and day>"28" and not int(year) % 4 ==0)
    not_valid_shorter_months = day>"30" and (month=="4" or month=="6" or month=="9" or month=="11")
    if month>"12" or day>"31" or hour>"23" or hour<"0"\
         or minutes>"59" or minutes<"0" or not_valid_february\
             or not_valid_shorter_months:
        raise ValueError("invalid date format! ")
    
    cure_date,cur_time = CURRENT_DATE.split()
    cur_year,cur_month,cur_day = cure_date.split("-")
    hour,minutes = time.split(":")
    cur_hour,cur_minute = cur_time.split(":")
    past_year = year<cur_year
    past_month = year==cur_year and month<cur_month
    past_day = year == cur_year and month==cur_month and day <cur_day
    past_hour = year == cur_year and month == cur_month and day == cur_day\
                 and hour<cur_hour
    past_minutes = year == cur_year and month == cur_month and day == cur_day\
                 and hour<cur_hour and minutes<cur_minute
    if past_year or past_month or past_day or past_hour or past_minutes:
        raise ValueError("cannot book in the past! ")

def validate_num_legal(rooms,room_id,num_plyers):
        room,room_idx = validate_room_id(room_id,rooms)
        if int(num_plyers)<room["min_players"] or int(num_plyers)>room["max_players"]:
            raise ValueError("room capacity isn't suited for this amount! ")

def validate_start_legal(rooms,room_id,date,time):
    room , room_idx = validate_room_id(room_id,rooms)
    bookings = storage.fetch_booking_from_json()
    for booking in bookings:
        booking_room_id = booking["room_id"]
        booking_room,idx = validate_room_id(booking_room_id,rooms)
        hour,minutes = booking["start_time"].split(":")
        time_hour,time_minutes = time.split(":")
        year,month,day=booking["booking_date"].split("-")
        our_year,our_month,our_day = date.split("-")
        if year==our_year and month == our_month\
            and day== our_day and check_dates_too_close(hour,minutes,\
                booking_room["duration"],time_hour,time_minutes,room["duration"]):
            raise ValueError("this date are already taken! ")

def check_dates_too_close(hour,minutes,duration,time_hour,time_minutes,time_duration):
    hour,minutes,time_hour,time_minutes = int(hour),int(minutes),int(time_hour),int(time_minutes)
    start_to_start = abs((hour*60 + minutes)-(time_hour*60+time_minutes))<15
    end_to_end = abs((hour*60 + minutes+duration)-(time_hour*60+time_minutes+time_duration))<15
    start_to_end = abs((hour*60 + minutes)-(time_hour*60+time_minutes+time_duration))<15
    end_to_start = abs((hour*60 + minutes+duration)-(time_hour*60+time_minutes))<15
    return start_to_start or end_to_end or start_to_end or end_to_start

def validate_booking_id(id_choice):
    bookings = storage.fetch_booking_from_json()
    if not id_choice.startswith("B") or not\
    id_choice[1:].isdigit():
        raise ValueError("id in wrong format! ")
    try:
        return validate_booking_id_exits(bookings,id_choice)
    except ValueError as e:
        raise ValueError(e)

def validate_booking_id_exits(bookings,id_choice):
    booking_idx = 0
    for booking in bookings:
        if booking["booking_id"] == id_choice:
            return booking,booking_idx
        booking_idx+=1
    raise ValueError("booking does not exists! ")
    
def validate_legal_date(user_date):
    try:
        year,month,day = user_date.split("-")
    except ValueError:
        raise ValueError("date is in the wrong format! ")
