accounts = { }

def create_account():
    acc_no = int(input("Enter the account number:"))

    if acc_no in accounts:
        print("The Accounts with "+acc_no+"exists")
    else:
        name = input("Enter the  Account holder Name:")
        balance = float(input("Enter the Initial Amount"))

        accounts[acc_no] = {
            "name":name,
            "balance":balance
        }
        print("Account created Successfully:")

def deposit():
    acc_no = int(input("Enter you account number:"))

    if acc_no in accounts:
        amount = float(input("Enter the amount :"))
        accounts[acc_no]["balance"] += amount
        print("An Amount of "+amount+" Deposited Successfully")
    else:
        print("Account not found")




def withdraw():
    acc_no = int(input("Enter your account number:"))

    if acc_no in accounts:
        amount = float(input("Enter the Withdraw amount:"))
        if amount< accounts[acc_no]["balance"]:
            accounts[acc_no]["balance"] -= amount;
            print("The amount of"+amount+"withdrawn successfully")
        else:
            print("Insufficient Funds")
    else:       
        print("Account not found")




def check_balance():
    acc_no = int(input("Enter your account Number:"))

    if acc_no in accounts:
        print("Account No :",acc_no)
        print("Balance:",accounts[acc_no]["balance"])


def view_account_details():
    acc_no = int(input("Enter your account number:"))

    if acc_no in accounts:
        print("Account number:",accounts[acc_no])
        print("Name of the Account holder:",accounts[acc_no]["name"])
        print("Balance", accounts[acc_no]["balance"])
    else:
        print("Account not found")
        

def delete_account():
    acc_no = int(input("Enter the Account number:"))

    if acc_no in accounts:
        del accounts[acc_no]
        print("Accounted Deleted")
    else:
        print("Account not found")
    








while True:
    print("/n --- BANK MANAGEMENT SYSTEM---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. View Account Details")
    print("6. Delete Account")
    print("7. Exit")

    choice = input("Enter the choice of Operation:")
    
    if choice == "1":
        create_account()
    elif choice =="2":
        deposit()
    elif choice =="3":
        withdraw()
    elif choice =="4":
        check_balance()
    elif choice  =="5":
        view_account_details()
    elif choice == "6":
        delete_account()
    elif choice  =="7":
        print("Thankyou for using our services")
        break
    else:
        print("Invalid Choice")

        
        
        
          
    
    
