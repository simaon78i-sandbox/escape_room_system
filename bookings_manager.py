import display_messages
import validation
import storage
from datetime import date
import datetime
import storage

CURRENT_DATE = datetime.datetime.now()


def manage_invitations():
    user_choice = ""
    while user_choice !="8":
        bookings = storage.fetch_booking_from_json()
        user_choice = input(display_messages.bookings_manager())
        match user_choice:
            case "1":
                create_new_booking()
            case "2":
                show_all_bookings(bookings)
            case "3":
                booking_id = input("please enter booking id: ")
                try:
                    validation.validate_booking_id(booking_id)
                except ValueError as e:
                    print(e)
                    return
                search_booking_by_id(booking_id)
            case "4":
                name = input("please enter customer name: ")
                try:
                    validation.validate_name(name)
                except ValueError as e:
                    print(e)
                    return
                search_bookings_by_name(name)
            case "5":
                user_date = input("please enter date: ")
                try:
                    validation.validate_legal_date(user_date)
                except ValueError as e:
                    print(e)
                    return
                search_bookings_by_date(user_date)
            case "6":
                update_booking_details()
            case "7":
                cancel_booking(bookings)
            case "8":
                ...
            case _:
                print("wrong choice! ")

def create_new_booking():
    room_id = input("enter room id: ")
    user_input =input("enter name,\
date(yyyy-mm-dd),start time(hh:mm),num of players: ")
        
    try:
        name,date,time,num_players = validation.validate_booking_details(room_id,user_input)
        rooms = storage.fetch_rooms_from_json()
        booking = {"booking_id":get_next_booking_id(),
        "customer_name":name,"room_id":room_id,"booking_date":date,
        "start_time":time,"players":int(num_players),
        "total_price":calculate_booking_price(date,rooms,room_id,num_players)
        ,"status":"Active","cancellation_fee":0.0
        }
        storage.add_to_booking(booking)

    except ValueError as e:
        print(f"error:{e}")
         
def get_next_booking_id():
    data = storage.fetch_booking_from_json()
    return "B" + str(int(data[-1]["booking_id"][1:])+1).zfill(3)

def calculate_booking_price(date_str,rooms,room_id,num_players):
    date_format = date.fromisoformat(date_str)
    room,room_idx = validation.validate_room_id(room_id,rooms)
    price = room["price_per_player"]*int(num_players)
    if int(num_players)<=6:
        price = price - price*0.1
    elif num_players>=7:
        price = price -price*0.15
    if date_format.isoweekday() in (5,6):
        price = price + 0.15*price
    return round(price,2)
    
def show_all_bookings(bookings):
    booking_counter = 1
    for booking in bookings:
        print(f"""===booking number {booking_counter }===""")
        show_booking(booking)
        booking_counter+=1

def show_booking(booking):
    print(f"""    
        booking_id:{booking["booking_id"]},
        customer_name:{booking["customer_name"]},
        room_id:{booking["room_id"]},
        booking_date:{booking["booking_date"]},
        start_time:{booking["start_time"]},
        players:{booking["players"]},
        total_price:{booking["total_price"]},
        status:{booking["status"]},
        cancellation_fee:{booking["cancellation_fee"]}
            
        """)

def search_booking_by_id(booking_id):
    bookings = storage.fetch_booking_from_json()
    for booking in bookings:
        if booking["booking_id"]== booking_id:
            show_booking(booking)
            return booking

def search_bookings_by_name(name):
    bookings = storage.fetch_booking_from_json()
    bookings_by_name =[]
    for booking in bookings:
        if booking["customer_name"]== name:
            bookings_by_name.append(booking)
    return show_all_bookings(bookings_by_name)

def search_bookings_by_date(user_date):
    bookings = storage.fetch_booking_from_json()
    bookings_by_date =[]
    for booking in bookings:
        if booking["booking_date"]== user_date:
            bookings_by_date.append(booking)
    return show_all_bookings(bookings_by_date)

def update_booking_details():
    booking_id = input("please enter booking id: ")
    booking = ""
    booking_idx = ""
    try:
        booking,booking_idx = validation.validate_booking_id(booking_id)
    except ValueError as e:
        print(f"error:{e}")
    try:
        user_choice = input(display_messages.update_booking_message())
        bookings = storage.fetch_booking_from_json()
        updated_booking = update_booking_by_value(booking,user_choice,booking_id)
    except ValueError as e:
        print(f"error:{e}")
    else:
        bookings.pop(booking_idx)
        bookings.insert(booking_idx,updated_booking)
        storage.update_bookings(bookings)

def update_booking_by_value(booking,user_choice,booking_id):
    rooms = storage.fetch_rooms_from_json()
    match user_choice:
        case "1":
            new_date = input("please enter new date: ")
            try:
                validation.validate_legal_date(new_date)
                time = booking["start_time"]
                validation.validate_date_format(new_date,time)
                validation.validate_start_legal(rooms,booking["room_id"],new_date,time)
            except ValueError as e:
                raise ValueError(e)
            booking["booking_date"] = new_date
            return booking
        case "2":
            new_time = input("please enter new time: ")
            try:
                validation.validate_activity_hours(rooms,new_time,booking["room_id"])
                date = booking["booking_date"]
                validation.validate_date_format(date,new_time)
                validation.validate_start_legal(rooms,booking["room_id"],date,new_time)
            except ValueError as e:
                raise ValueError(e)
            booking["start_time"] = new_time
            return booking
        case "3":
            num_players = input("please enter new num of players: ")
            try:
                validation.validate_num_vals(num_players)
                validation.validate_num_legal(rooms,booking["room_id"],num_players)
            except ValueError as e:
                raise ValueError(e)
            booking["players"] = num_players
            return booking
        case _:
            print("wrong choice! ")
        

def cancel_booking(bookings):
    booking_id = input("please enter booking id: ")
    try:
        booking,booking_idx = validation.validate_booking_id(booking_id)
    except ValueError as e:
        print(f"error:{e}")
    if booking["status"]== "Cancelled":
        print("cannot cancale a cancelled booking")
        return
    else:
        booking["status"] = "Cancelled"
        booking["cancellation_fee"] = calculate_fee(booking)
        bookings.pop(booking_idx)
        bookings.insert(booking_idx,booking)
        storage.update_bookings(bookings)


def calculate_fee(booking):
    date,time = booking["booking_date"],booking["start_time"]
    year,month,day = date.split("-")
    hour,minute = time.split(":")
    cur_time = datetime.datetime(int(year),int(month),int(day),int(hour),int(minute))
    diff = abs((CURRENT_DATE)-(cur_time))
    if diff<datetime.timedelta(hours=6):
        return booking["total_price"] *0.5
    elif diff<datetime.timedelta(hours=24):
        return booking["total_price"] *0.25
    return 0


