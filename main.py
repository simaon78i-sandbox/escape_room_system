import display_messages
import rooms_manager
import bookings_manager
import storage

def main():
    user_choice = ""
    while user_choice!="4":
        user_choice = input(display_messages.menu_message())
        match user_choice:
            case "1":
                rooms_manager.manage_rooms()
            case "2":
                bookings_manager.manage_invitations()
            case "3":
                ...
            case "4":
                ...
            case _:
                print("wrong choice please try again! ")

if __name__=="__main__":
    storage.create_files()
    main()