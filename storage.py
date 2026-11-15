import json

def create_files():
    try:
        with open("bookings.json","r",encoding="utf-8") as js:
            ...
    except FileNotFoundError:
        with open("bookings.json","w",encoding="utf-8") as js:
            json.dump([],js,indent=2)
    try:
        with open("rooms.json","r",encoding="utf-8") as js:
            ...
    except FileNotFoundError:
        with open("rooms.json","w",encoding="utf-8") as js:
            json.dump([],js,indent=2)

def fetch_booking_from_json():
    with open("bookings.json","r",encoding="utf-8") as js:
            data = json.load(js)
            return data


def fetch_rooms_from_json():
    with open("rooms.json","r",encoding="utf-8") as js:
            data = json.load(js)
            return data

def add_to_rooms(room):
    data = fetch_rooms_from_json()
    data.append(room)
    with open("rooms.json","w",encoding="utf-8") as js:
        json.dump(data,js,indent=2)
    
def add_to_booking(booking):
    data = fetch_booking_from_json()
    data.append(booking)
    with open("bookings.json","w",encoding="utf-8") as js:
        json.dump(data,js,indent=2)

def update_file(rooms):
    with open("rooms.json","w",encoding="utf-8") as js:
        json.dump(rooms,js,indent=2)

def update_bookings(bookings):
    with open("bookings.json","w",encoding="utf-8") as js:
        json.dump(bookings,js,indent=2)

    
    