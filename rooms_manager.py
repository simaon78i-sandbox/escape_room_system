import display_messages
import storage
import validation

def manage_rooms():
    user_choice = ""
    while user_choice !="6":
        user_choice = input(display_messages.rooms_message())
        match user_choice:
            case "1":
                show_all_rooms()
            case "2":
                id_choice = input("please enter room id: ")
                show_room_by_id(id_choice)
            case "3":
                room_details = input("""enter:<name>,<difficulty(easy/medium/hard)>,
<duration>,<min capacity>,<max capacity>,<ticket price>: """)
                add_new_room(room_details)
            case "4":
                update_room_details()
            case "5":
                update_room_status()
            case "6":
                ...
            case _:
                print("wrong choice please try again! ")


def show_all_rooms():
    rooms = storage.fetch_rooms_from_json()
    print(display_rooms(rooms))

def display_rooms(rooms):
    message = f""""""
    for room in rooms:
        message +=f"""
        room_id:{room["room_id"]},
        name:{room["name"]},
        difficulty:{room["difficulty"]},
        duration:{room["duration"]},
        min_players:{room["min_players"]},
        max_players:{room["max_players"]},
        price_per_player:{room["price_per_player"]},
        is_active:{room["is_active"]}

        """
    return message

def show_room_by_id(id_choice):
    data = storage.fetch_rooms_from_json()
    try:
        room,room_idx = validation.validate_room_id(id_choice,data)
    except ValueError as e:
        print(f"error:{e}")
    else:
        print(display_rooms([room]))
        return room,room_idx

def add_new_room(room_details):
    try:
        name,difficulty,duration,min_players,max_players,price_per_player \
        = validation.validate_room_details(room_details)
    except ValueError as e:
        print(f"error:{e}")
    else:
        room_id = get_next_id()
        room = {"room_id":room_id,"name":name,"difficulty":difficulty,
                "duration":int(duration),"min_players":int(min_players),
                "max_players":int(max_players),"price_per_player":int(price_per_player),
                "is_active":True}
        storage.add_to_rooms(room)

def get_next_id():
    data = storage.fetch_rooms_from_json()
    if data == []:
        return "R001"
    last_room_id = data[-1]["room_id"]
    formatted_num = str(int(last_room_id[1:])+1).zfill(3)
    return f"R{formatted_num}"

def update_room_details():
    room_id = input("please enter room id: ")
    room = ""
    room_idx = ""
    try:
        room,room_idx = show_room_by_id(room_id)
    except ValueError as e:
        print(f"error:{e}")
    else:
        user_choice = input(display_messages.update_message())
        rooms = storage.fetch_rooms_from_json()
        updated_room = update_room_by_value(room,user_choice)
        rooms.pop(room_idx)
        rooms.insert(room_idx,updated_room)
        storage.update_file(rooms)

def update_room_by_value(room,user_choice):
    match user_choice:
        case "1":
            new_name = input("enter new name: ")
            room["name"]=new_name
            return room
        case "2":
            difficulty = input("enter new difficulty val: ")
            try:
                validation.validate_difficulty(difficulty)
            except ValueError as e:
                print(f"error:{e}")
            else:
                room["difficulty"]= difficulty
                return room
        case "3"|"4"|"5"|"6":
            return update_num_value(room,user_choice)
        case _:
            print("wrong choice! ")
        
                
def update_num_value(room,user_choice):
    new_value = input("enter new value: ")
    try:
        validation.validate_num_vals(new_value)
    except ValueError as e:
        print(f"error:{e}")
    else:
        match user_choice:
            case "3":
                room["duration"] = new_value
            case "4":
                room["min_players"] = new_value
            case "5":
                room["max_players"] = new_value
            case "6":
                room["price_per_player"] = new_value
    return room


def update_room_status():
    room_id = input("enter room id")
    room,room_idx = show_room_by_id(room_id)
    room["is_active"] = not room["is_active"]
    rooms = storage.fetch_rooms_from_json()
    rooms.pop(room_idx)
    rooms.insert(room_idx,room)
    storage.update_file(rooms) 