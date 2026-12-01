# Create an ATM simulator that verifies a PIN and allows users to check their balance, deposit money, withdraw money, and exit while handling invalid inputs and insufficient balance.
balance = 10000
pin = input("Enter the pin: ")

if pin == "1234":
    print("Welcome to ATM!")

    while True:
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your balance is:", balance)
        elif choice == "2":
            deposit = int(input("Enter deposit amount: "))
            balance += deposit
            print("Successfully deposited!")
            print("Current Balance:", balance)
        elif choice == "3":
            withdraw = int(input("Enter withdrawal amount: "))
            if withdraw <= balance:
                balance -= withdraw
                print("Successfully withdrew money!")
                print("Current Balance:", balance)
            else:
                print("Insufficient balance!")
        elif choice == "4":
            break
        else:
            print("Invalid choice!")
else:
    print("Incorrect pin!")
