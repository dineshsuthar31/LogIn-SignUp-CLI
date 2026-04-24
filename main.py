from db import create_table
from auth import login, signup

create_table()

while True:
    print("\n1. Press 1 For -> Login")
    print("2. Press 2 For -> Signup")
    print("3. Press 3 For -> Exit")

    choice = int(input("Enter option: "))

    if choice == 1:
        login()

    elif choice == 2:
        signup()

    elif choice == 3:
        print("Bye Bye")
        break

    else:
        print("Invalid option")
