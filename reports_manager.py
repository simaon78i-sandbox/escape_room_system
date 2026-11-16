import display_messages
import storage
import validation
from datetime import date

def manage_reports():
    user_choice = ""
    while user_choice != "8":
        user_choice = input(display_messages.reports_manager())
        match user_choice:
            case "1":
                print("===total active rooms===")
                print(f"{count_bookings("Active")}")
            case "2":
                print("===total Canceled rooms===")
                print(f"{count_bookings("Cancelled")}")
            case "3":
                print("===total Canceled rooms===")
                print(f"{count_bookings("Active","income")}")
            case "4":
                print("===total Canceled rooms===")
                print(f"{count_bookings("Cancelled",None,"fee")}")
            case "5":
                print("===most popular room")
                print(f"{rooms_number(["Active"])}")
            case "6":
                print("===number of bookings in each room===")
                rooms_num_dict=rooms_number(["Active","Cancelled"])
                display_bookings_per_room(rooms_num_dict)
            case "7":
                get_percentage_capacity()
            case "8":
                ...
            case _:
                print("invalid choice! ")

def count_bookings(param,income=None,fee=None):
    bookings = storage.fetch_booking_from_json()
    number_generic = 0
    for booking in bookings:
        if booking["status"] == param:
            if income:
                number_generic+=booking["total_price"]
            elif fee:
                number_generic+=booking["cancellation_fee"]
            else:
                number_generic +=1
    return number_generic

def rooms_number(preferences):
    bookings = storage.fetch_booking_from_json()
    rooms_num_dict = {}
    for booking in bookings:
        if booking["status"] in preferences:
            if not rooms_num_dict.get(booking["room_id"]):
                rooms_num_dict[booking["room_id"]]=1
            else:
                rooms_num_dict[booking["room_id"]]+=1
    sorted_dict = {key:value for key,value in sorted(rooms_num_dict.items(),\
        key=lambda item:item[1],reverse=True)}
    if len(preferences)==1:
        return next(iter(sorted_dict))
    return rooms_num_dict

def display_bookings_per_room(rooms_num_dict):
    rooms_counter =1
    for key,val in rooms_num_dict.items():
        print(f"room {key}")
        print(f"number of bookings: {val}")

def get_percentage_capacity():
    bookings = storage.fetch_booking_from_json()
    rooms = storage.fetch_rooms_from_json()
    room_id = input("please enter room id: ")
    user_date = input("please enter a specific date: ")
    try:
        room,room_idx=validation.validate_room_id(room_id,rooms)
        validation.validate_legal_date(user_date)
    except ValueError as e:
        print(f"error:{e}")
    else:
        minutes_of_capacity = 0
        year,month,day = user_date.split("-")
        format_date = date(int(year),int(month),int(day))
        for booking in bookings:
            if booking["room_id"] == room_id:
                b_year,b_month,b_day = booking["booking_date"].split("-")
                b_format_date = date(int(b_year),int(b_month),int(b_day))
                if b_format_date == format_date:
                    minutes_of_capacity+=room["duration"]+15
        print(f"the percentage is: {100*(minutes_of_capacity/(12*60))}%")




