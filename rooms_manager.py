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
                room_details = input("enter:<name>,<difficulty>,<duration>,<min capacity>,<max capacity>,<ticket price>: ")
                add_new_room(room_details)
            case "4":
                ...
            case "5":
                ...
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
        room = validation.validate_room_id(id_choice,data)
    except ValueError as e:
        print(f"error:{e}")
    else:
        print(display_rooms([room]))

def add_new_room(room_details):
    try:
        validation.validate_room_details(room_details)
    except ValueError as e:
        print(f"error:{e}")
    else:
        ...


