print("Program started")
accounts = {}
current_acc = None


def create_account():
    global current_acc

    acc_no = int(input("Enter account number: "))

    if acc_no in accounts:
        print("Account already exists")
        return

    name = input("Enter name: ")
    balance = float(input("Enter initial amount: "))
    pin = input("Set a 4-digit PIN: ")

    accounts[acc_no] = {
        "name": name,
        "balance": balance,
        "pin": pin
    }

    current_acc = acc_no
    print("Account created & logged in!")


def login():
    global current_acc

    acc_no = int(input("Enter account number: "))
    pin = input("Enter PIN: ")

    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        current_acc = acc_no
        print("Login successful!")
    else:
        print("Invalid account or PIN")


def logout():
    global current_acc
    current_acc = None
    print("Logged out. Another user can log in.")


def deposit():
    if current_acc is None:
        print("Login first")
        return

    amount = float(input("Enter amount: "))
    accounts[current_acc]["balance"] += amount
    print("Deposit successful")

def view_account_details():
    if current_acc is None:
        print("Please login first")
        return

    print("\n--- ACCOUNT DETAILS ---")
    print("Account No:", current_acc)
    print("Name:", accounts[current_acc]["name"])
    print("Balance:", accounts[current_acc]["balance"])

def withdraw():
    if current_acc is None:
        print("Login first")
        return

    amount = float(input("Enter amount: "))
    if amount <= accounts[current_acc]["balance"]:
        accounts[current_acc]["balance"] -= amount
        print("Withdraw successful")
    else:
        print("Insufficient funds")


def check_balance():
    if current_acc is None:
        print("Login first")
        return

    print("Balance:", accounts[current_acc]["balance"])


while True:
    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1. Create Account")
    print("2. Login")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Check Balance")
    print("6. View Account Details")  
    print("7. Logout")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        login()
    elif choice == "3":
        deposit()
    elif choice == "4":
        withdraw()
    elif choice == "5":
        check_balance()
    elif choice == "6":
        view_account_details()   
    elif choice == "7":
        logout()
    elif choice == "8":
        print("Thank you for using our services")
        break
    else:
        print("Invalid choice")
