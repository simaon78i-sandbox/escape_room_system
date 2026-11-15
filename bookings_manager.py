import display_messages
import validation
import storage

def manage_invitations():
    user_choice = ""
    while user_choice !="8":
        user_choice = input(display_messages.bookings_manager())
        match user_choice:
            case "1":
                create_new_booking()
            case "2":
                ...
            case "3":
                ...
            case "4":
                ...
            case "5":
                ...
            case "6":
                ...
            case "7":
                ...
            case "8":
                ...
            case _:
                print("wrong choice! ")

def create_new_booking():
    room_id = input("enter room id: ")
    user_input =input("enter name,\
date(yyyy-mm-dd),start time(hh:mm),num of players")
        
    try:
        validation.validate_room_id(room_id)
        validation.validate_booking_details(user_input)
    except ValueError as e:
        print(f"error:{e}")
    else:
