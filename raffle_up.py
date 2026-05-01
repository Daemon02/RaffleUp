import random

users = []

def add_user(user_list):
    print("-" * 30)
    new_user = input("Enter the username to add: ")
    user_list.append(new_user)
    input("Press Enter to continue...")

def view_users(user_list):
    print("-" * 30)
    for index, user in enumerate(user_list, start=1):
        print(f"{index}- Username: {user}")
    print("-" * 30)
    input("Press Enter to continue...")

def pick_winner(user_list):
    print("-" * 30)
    try:
        count = int(input("How many people should be selected?: "))
        if count > len(user_list):
            print("Error: Not enough users in the list!")
        else:
            winners = random.sample(user_list, count)
            for index, winner in enumerate(winners, start=1):
                print(f"{index}- Winner: {winner}")
    except ValueError:
        print("Please enter a valid number!")
    input("Press Enter to continue...")

def shuffle_users(user_list):
    print("-" * 30)
    random.shuffle(user_list)
    for index, user in enumerate(user_list, start=1):
        print(f"{index}- Username: {user}")
    print("-" * 30)
    input("Press Enter to continue...")

while True:
    print("\n***** WELCOME TO RAFFLE APP *****")
    print("1- Add User\n2- View Users\n3- Pick Winners\n4- Shuffle List\n5- Exit")
    
    try:
        choice = int(input("Make your choice: "))
        
        if choice == 1:
            add_user(users)
        elif choice == 2:
            view_users(users)
        elif choice == 3:
            pick_winner(users)
        elif choice == 4:
            shuffle_users(users)
        elif choice == 5:
            print("Exiting... Good luck!")
            break
        else:
            print("Please make a valid choice!!")
    except ValueError:
        print("Invalid input! Please enter a number.")
