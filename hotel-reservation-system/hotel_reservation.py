#🏨 Hotel Reservation System
#Features
#1. Show rooms
#2. Reserve room
#3. Cancel reservation
#4. Search room
#5. Show available rooms
#6. Show reserved rooms
#7. Exit



def header (name):
    print("")
    print("*********************")
    print("Welcome to", name,"Hotel")
    print("*********************")
    print("")

def menu():
    print("")
    print("""1: Show rooms
2: Reserve room
3: Cancel reservation
4: Search room
5: Show available rooms
6: Show reserved rooms
7: Exit""")

##menu()


header ("Star")

rooms = {
101: "Available",
102: "Available",
103: "Available",
104: "Available",
105: "Available",
106: "Available",}

available_rooms = {
101: "Available",
102: "Available",
103: "Available",
104: "Available",
105: "Available",
106: "Available",}

reserved_rooms = {}


while True:
    try:

        menu()
        print("")
        choice = int(input("Enter your choice: "))
        print("")
        while not choice in [1,2,3,4,5,6,7]:
            choice = int(input("Enter a number between 1 and 7: "))

        if choice == 1:
            print("***Rooms Info***")
            print("")

            for key, value in rooms.items():
                print(f"{key:5}: {value}")  

        elif choice ==2:
            reserve = int(input("Enter the room number: "))  
            print("")
            

            if reserve in reserved_rooms.keys():
                print(f"The room number {reserve} is not available.")
    
            elif reserve not in rooms.keys():
                print(f"Room number {reserve} doesn't exist.")   
                print("")

            else:
                print(f"Room number {reserve}, reserved successfully.") 
                print("") 
                reserved_rooms.update({reserve: "Reserved"})   
                available_rooms.pop(reserve) 

        elif choice == 3:
            cancel = int(input("Enter the room number: "))  
            print("")      

            if not cancel in rooms.keys():
                print(f"Room number {cancel} doesn't exist.")
                print("")

            elif not cancel in reserved_rooms.keys():
                print(f"Room number {cancel} is not reserved.")
                print("")

           
            else:
                print(f"Room number {cancel} cancelled successfully.")    
                print("")

                available_rooms.update({cancel: "Available"})
                reserved_rooms.pop(cancel)

        elif choice == 4:
            search = int(input("Enter the room number: "))
            print("")
            if not search in rooms.keys():
                print(f"Room number {search} wasn't found!")
                print("")
            else:
                print(f"Room number {search} was found successfully!")    
                print("")

        elif choice == 5:
            if available_rooms == {}:
                print("There in no available rooms left.")
            else:
                print("***Available rooms***")
                print()
                for key, value in available_rooms.items():
                    print(f"{key:5}: {value}")

        elif choice == 6:
            if reserved_rooms == {}:
                print("***Reserved rooms***")
                print("")
                print("There is no reserved rooms yet.")
                print("")

            else:    
                for key, value in reserved_rooms.items():
                    print(f"{key}: {value}")  

        elif choice == 7:
            print("Have a nice day!")  
            print("")
            break                

    except ValueError:
        print("")
        print("Enter a valid number please!")  
        print("")  