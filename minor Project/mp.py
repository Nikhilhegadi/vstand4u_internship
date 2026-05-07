# Bank Management System

accounts = {}

def create_account():
    acc_no = input("Enter Account Number: ")
    
    if acc_no in accounts:
        print("Account already exists")
    else:
        name = input("Enter Customer Name: ")
        balance = float(input("Enter Initial Deposit: "))
        
        accounts[acc_no] = {
            "name": name,
            "balance": balance
        }
        
        print("Account Created Successfully")


def deposit():
    acc_no = input("Enter Account Number: ")
    
    if acc_no in accounts:
        amount = float(input("Enter Deposit Amount: "))
        accounts[acc_no]["balance"] += amount
        print("Amount Deposited Successfully")
    else:
        print("Account not found")


def withdraw():
    acc_no = input("Enter Account Number: ")
    
    if acc_no in accounts:
        amount = float(input("Enter Withdrawal Amount: "))
        
        if amount <= accounts[acc_no]["balance"]:
            accounts[acc_no]["balance"] -= amount
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")
    else:
        print("Account not found")


def check_balance():
    acc_no = input("Enter Account Number: ")
    
    if acc_no in accounts:
        print("Available Balance:", accounts[acc_no]["balance"])
    else:
        print("Account not found")


def view_details():
    acc_no = input("Enter Account Number: ")
    
    if acc_no in accounts:
        print("Account Number:", acc_no)
        print("Customer Name:", accounts[acc_no]["name"])
        print("Balance:", accounts[acc_no]["balance"])
    else:
        print("Account not found")


def delete_account():
    acc_no = input("Enter Account Number: ")
    
    if acc_no in accounts:
        del accounts[acc_no]
        print("Account Deleted")
    else:
        print("Account not found")


while True:
    print("\n--- BANK MANAGEMENT SYSTEM ---")
    print("1.Create Account")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Check Balance")
    print("5.View Account Details")
    print("6.Delete Account")
    print("7.Exit")
    
    choice = input("Enter Choice: ")
    
    if choice=="1":
        create_account()
    elif choice=="2":
        deposit()
    elif choice=="3":
        withdraw()
    elif choice=="4":
        check_balance()
    elif choice=="5":
        view_details()
    elif choice=="6":
        delete_account()
    elif choice=="7":
        print("Thank You")
        break
    else:
        print("Invalid Choice")
