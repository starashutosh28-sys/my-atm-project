pin = 1234
balance = 10000

print("===== WELCOME TO PYTHON ATM =====")
user_pin = int(input("Enter your PIN: "))
if user_pin == pin:
    while True:
        print("Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print("Your Balance is: Rs.", balance)
        elif choice == 2:
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                balance = balance + amount
                print("Money Deposited Successfully!")
                print("Updated Balance: Rs.", balance)
            else:
                print("Invalid Amount!")
        elif choice == 3:
            amount = float(input("Enter withdrawal amount: "))
            if amount > 0:
                if amount <= balance:
                    balance = balance - amount
                    print("Withdrawal Successful!")
                    print("Updated Balance: Rs.", balance)
                else:
                    print("Insufficient Balance!")
            else:
                print("Invalid Amount!")
        elif choice == 4:

            print("Thank You for Using Python ATM!")
            break
        else:
            print("Invalid Choice! Please Try Again.")
else:
    print("Incorrect PIN! Access Denied.")