#Banking Program

def show_balance(balance):
    print(f"Your Balance is ${balance:.2f}")

def deposit():
    amount = float(input("Enter Amount to Deposit: "))
    return amount

def withdraw(balance):
    amount = float(input("Enter Amount to Withdraw: "))

    if amount > balance:
        print("Insufficient Funds")
        return 0
    elif amount < 0:
        print("Amount must be greater then 0")
        return 0
    else:
        return amount

def main():
    balance = 0
    is_running = True

    while is_running:
        print("Banking program")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter Your choice between 1-4: ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposit()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            is_running = False
        else:
            print("Not a Appropriate choice")

    print("Thank You Have A Nice Day!!")

main()