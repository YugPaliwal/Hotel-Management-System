#--------Hotel Management System-------

Hotel_Room={
    101:{"Status":"Available" , "Name":None , "Days":0 , "Amount":0},
    102:{"Status":"Available" , "Name":None , "Days":0 , "Amount":0},
    103:{"Status":"Available" , "Name":None , "Days":0 , "Amount":0},
    104:{"Status":"Available" , "Name":None , "Days":0 , "Amount":0},
    105:{"Status":"Available" , "Name":None , "Days":0 , "Amount":0},
    }

Rprice = 1000 #per day

#====Room Booking====

def room_book():
    print('\n----ROOM BOOKING----')
    c_name=input('Enter Customer Name:')
    print('\nAvailable Rooms:')


    for room,details in Hotel_Room.items():
        if details ["Status"] == "Available":
            print(room,end="   ")
    print("\n ")

    Room_num=int(input("Select Room Number:"))

    if Room_num in Hotel_Room and Hotel_Room [Room_num]["Status"] == "Available":
        days = int(input("How many days will you stay:"))
        amount = days * Rprice

        Hotel_Room [Room_num]["Status"] = "Booked"
        Hotel_Room [Room_num]["Name"] = c_name
        Hotel_Room [Room_num]["Days"] = days
        Hotel_Room [Room_num]["Amount"] = amount
    
        print("\nTotal Amount: Rs",amount)
        print('Room',Room_num,'booked successfully for',c_name)
    else:
        print("Invailed Details")

#====Room Status====

def room_status():
    print("\n-----Room Status-----")
    for room , details in Hotel_Room.items():
        print(f"Room {room}: {details ['Status']}")

#=====Customer Details=====
def cus_details():
    print('\n-----Customer Details-----')
    for room , details in Hotel_Room.items():
        if details ["Status"] == "Booked":
            print(f"Room {room} : {details['Name']} | Days:{details['Days']} | Amount:Rs{details['Amount']}")
    print()

#====Check-out====
def check_out():
    print('\n-----Check Out-----')
    room_num=int(input('Enter Room Number for Checkout:'))
    if room_num in Hotel_Room and Hotel_Room [room_num]["Status"] == "Booked":

        print(f'\nCustomer:{c_name}')
        print(f'Total Bill: Rs{amount}')
    
        Hotel_Room [room_num]["Status"] = "Available"
        Hotel_Room [room_num]["Name"] = None
        Hotel_Room [room_num]["Days"] = 0
        Hotel_Room [room_num]["Amount"] = 0    

        print('Check-Out Successful!')
    else:
        print("Invailed Room Number")

##====Menu====
def menu():
    while True:
        print('\n===== HOTEL MANAGEMENT SYSTEM =====')
        print('1. Book a Room')
        print('2. Room Status')
        print('3. Customer Details')
        print('4. Check-Out')
        print('5. Exit')
        choice=input("Enter your choice:")
        
        if choice == '1' :
            room_book() 
        elif choice == '2' :
            room_status()
        elif choice == '3' :
            cus_details()
        elif choice == '4' :
            check_out()
        elif choice == '5' :
            print("Thank you for using hotel management System")
            break
        else:
            print('invalid Choice')
menu()
