import datetime



def show_balance():
    print(f"Your balance is ${balance: .2f}")


def deposit():
    amount = float(input("Enter the amount you want to deposit: "))
    
    if amount < 0:
        print("Amount cant be less than zero")
        return 0

    else:
        return amount



def withdraw():
    amount = float(input("Enter the amount to withdraw: "))

    if amount > balance:
        print("Insufficient funds in your account:")
        return 0
    
    elif amount < 0:
        print("Amount must be greater than zero")
        return 0
    else:
        return amount
        


balance = 0
isrunning = True

while isrunning:
    print("Bank programme")
    print("1. Check balance")
    print("2. Deposit cash to your account")
    print("3. Withdraw cash")
    print("4. Exit")

    
    choice = input("Enter your choise (1-4): ")

    if choice == "1":
        show_balance()

    elif choice == "2":
        balance += deposit()

    elif choice == "3":
        
        balance-=withdraw()


    elif choice == "4":
        
        isrunning = False
    else:
        print("That is an invalid choice")


print("Welcome! Have a nice day")


