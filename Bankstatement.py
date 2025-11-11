import os

def clear_screen():
    os.system('cls')

def wait_for_keypress():
    os.system('pause')

def is_numeric(num):
    try:
        val = int(num)
        return True
    except ValueError:
        try:
            float(num)
            return True
        except ValueError:
            return False

# ===================================================
database = {
    'RichJohnAlbaran': {
        'password': "1234",
        'fullname': "Rich John Albaran",
        'age': 19,
        'balance': 10000.00
    },
    'JohnDoe123': {
        'password': "4321",
        'fullname': "John Doe",
        'age': 25,
        'balance': 20000.00
    },
    'JaneDoe321': {
        'password': "5678",
        'fullname': "Jane Doe",
        'age': 30,
        'balance': 30000.00
    }
}

# ===============================================

is_user_logged_in = False
current_user = ''

def main_menu(logged_in):

    clear_screen()
    # print(f"{current_user}")
    print()
    print("BANKING SYSTEM MENU")
    print("===================")
    if logged_in:
        valid_choices = [3,4,5,6,7]
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Funds")
        print()
        print("7. Logout")
    else:
        valid_choices = [1,2,7]
        print("1. Login")
        print("2. Register")
        print()
        print("7. Exit")
    print("-------------------")
    selected = input("Enter your choice>> ")

    return selected

#  =============================================================== 
def login():
    global current_user
    if is_user_logged_in:
        print("You are already logged in!")
        login_success = True
    else:
        print()
        username = input("Enter your username: ")
        password = input("Enter your password: ")

        if username in database and database[username]['password'] == password:
            login_success = True
            print("Login succesful!")
            current_user = username
        else:
            login_success = False
            print("Login failed. Incorrect username or password.")
            current_user = ''
        
    return login_success

#  =============================================================== 
def logout(is_user_logged_in):
    if is_user_logged_in:
        print("Logout!")
        current_user = ''
        return False

#  =============================================================== 
def register_account():
    print("\nUser Registration")
    username = input("Enter your username: ").strip()

    if len(username) > 0:
        while username in database:
            print("Username already taken. Please choose another.")
            username = input("Enter username: ")
        
        password = input("Enter password: ")
        fullname = input("Enter fullname: ")
        age = input("Enter age     : ")

        database[username] = {"password": password, "fullname": fullname, "age": age, "balance": 0.00}
        
        print("Account successfully registered!")
    else:
        print("Username should not be blank!")

    return

#  =============================================================== 
def check_balance(username):
    print(f"\nYour current balance is: {round(float(database[username]["balance"]),2)}\n")
    return

#  =============================================================== 
def deposit(username):
    print("\nDeposit Transaction")
    amount = input("Amount to deposit: ")
    if is_numeric(amount):
        amount = float(amount)
        database[username]["balance"] += amount
        print(f"Transaction successful. New balance is: {round(float(database[username]["balance"]),4)}\n")
    else:
        amount = 0.00
        print("Deposit transaction failed!")   
    
    return

#  =============================================================== 
def withdraw(username):
    print("\nWithdrawal Transaction")
    amount = input("Amount to withdraw: ")
    if is_numeric(amount):
        amount = float(amount)
        if amount > database[username]["balance"]:
            print("\nNot enough balance. Transaction failed!")
            print(f"Your current balance is: {round(database[username]["balance"],2)}\n")
        else:
            database[username]["balance"] -= amount
            print(f"Transaction successful! New balance is: {round(database[username]["balance"],2)}\n")
    else:
        print("Withdrawal tansaction failed!")

    return

#  =============================================================== 
def transfer_funds(username):
    print("\nFund Transfer Transaction")
    recipient = input("Recipient's username: ").strip()
    if recipient.lower() == username.lower():
        print("You cannot transfer to your own account!")
    else:
        if recipient in database:
            amount = input("Amount to transfer: ")
            if is_numeric(amount):
                amount = float(amount)
                if amount > database[username]["balance"]:
                    print("Insufficient funds. Transfer failed.")
                else:
                    database[username]["balance"] -= amount
                    database[recipient]["balance"] += amount
                    print(f"Transaction successful. Your new balance is: {database[username]["balance"]}")
            else:
                print("Invalid entry! Fund Transfer transaction failed.")
        else:
            print("Recipient not found. Transfer failed.")

    return

#  ===============================================================   
choice = 999

while choice != '7':
    while True:
        choice = main_menu(is_user_logged_in)
        if not is_user_logged_in:
            if choice == '1': #Login
                is_user_logged_in = login()
            elif choice == '2': #Register
                register_account()
            elif choice == '7': #Exit
                break
            else:
                print("Valid choices are 1,2,7!")
        else:
            if choice == '1': #Check Balance
                check_balance(current_user)
            elif choice == '2': #Deposit
                deposit(current_user)
            elif choice == '3': #Withdraw fund
                withdraw(current_user)
            elif choice == '4': #Transfer Fund
                transfer_funds(current_user)
            elif choice == '7': #Logout
                is_user_logged_in = logout(is_user_logged_in)
            else:
                print("Valid choices are 1,2,3,4,7!")

        wait_for_keypress()

    print("Thank You!")