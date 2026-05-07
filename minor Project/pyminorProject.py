accounts = {}
current_acc = None   


def login():
    global current_acc
    acc_no = int(input("Enter your account number: "))

    if acc_no in accounts:
        current_acc = acc_no
        print("Logged in successfully!")
    else:
        print("Account not found. Please create one first.")


def create_account():
    global current_acc
    acc_no = int(input("Enter account number: "))

    if acc_no in accounts:
        print("Account already exists")
    else:
        name = input("Enter Account holder Name: ")
        balance = float(input("Enter Initial Amount: "))

        accounts[acc_no] = {
            "name": name,
            "balance": balance
        }

        current_acc = acc_no
        print("Account created & logged in!")


def deposit():
    if current_acc is None:
        print("Please login first")
        return

    amount = float(input("Enter amount: "))
    accounts[current_acc]["balance"] += amount
    print(f"₹{amount} deposited successfully")


def withdraw():
    if current_acc is None:
        print("Please login first")
        return

    amount = float(input("Enter amount: "))
    if amount <= accounts[current_acc]["balance"]:
        accounts[current_acc]["balance"] -= amount
        print(f"₹{amount} withdrawn successfully")
    else:
        print("Insufficient funds")


def check_balance():
    if current_acc is None:
        print("Please login first")
        return

    print("Balance:", accounts[current_acc]["balance"])


def view_account_details():
    if current_acc is None:
        print("Please login first")
        return

    print("Account No:", current_acc)
    print("Name:", accounts[current_acc]["name"])
    print("Balance:", accounts[current_acc]["balance"])


def delete_account():
    global current_acc

    if current_acc is None:
        print("Please login first")
        return

    del accounts[current_acc]
    print("Account deleted")
    current_acc = None  # logout after deletion


def logout():
    global current_acc
    current_acc = None
    print("Logged out successfully")


while True:
    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1. Create Account")
    print("2. Login")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Check Balance")
    print("6. View Account Details")
    print("7. Delete Account")
    print("8. Logout")
    print("9. Exit")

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
        delete_account()
    elif choice == "8":
        logout()
    elif choice == "9":
        print("Thank you for using our services")
        break
    else:
        print("Invalid choice")
