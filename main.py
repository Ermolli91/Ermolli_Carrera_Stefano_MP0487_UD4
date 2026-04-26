import random

def login():
    name = input("Please insert your name \n")
    print(f"Hello {name}")

def menu():
    print("MENU")
    print("1 - Balance \n2 - Deposit \n3 - Withdrawal \n4 - Exit")
    selection = input("Please select the transaction \n")
    selectionInt = int(selection)
    
    match selectionInt:
        case 1:
            print("Balance")
            balance()
        case 2:
            print("Deposit")
            deposit()
        case 3:
            print("Withdrawal")
            withdrawal()
        case 4:
            print("Exit")
            exitProgram()
        case _:
            print("Please try again")

def returnMenu():
    while(True):
        selection = input("Please press 1 to return to the menu \n")
        selectionInt = int(selection)
        if selectionInt == 1:
            menu()
        else:
            print("Please try again")
            continue

accountBalance = random.randrange(0, 1000)

def balance():
    print(f"Your current balance is {accountBalance:,.2f} EUR")
    returnMenu()

def deposit():
    global accountBalance
    depositMoney = input("Please insert your deposit \n")
    depositMoneyInt = int(depositMoney)
    accountBalance += depositMoneyInt
    print(f"Your current balance is {accountBalance:,.2f} EUR")
    return balance

def withdrawal():
    global accountBalance
    withdrawalMoneyInt = 0
    
    while(True):
        withdrawalMoney = input("Please insert your withdrawal \n")
        withdrawalMoneyInt = int(withdrawalMoney)
        if withdrawalMoneyInt > accountBalance:
            print("Insufficient funds. Please try again.")
            continue
        else:
            accountBalance -= withdrawalMoneyInt
            break
    print(f"Your current balance is {accountBalance:,.2f} EUR")
    return balance

def exitProgram():
    exit()

personLogin = login()
accessMenu = menu()