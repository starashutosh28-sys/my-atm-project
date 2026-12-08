import json

# Function 1: Read JSON File

def load_data():

    with open("atm_data.json", "r") as file:
        data = json.load(file)

    return data


# Function 2: Save JSON File

def save_data(data):

    with open("atm_data.json", "w") as file:
        json.dump(data, file, indent=4)


# Function 3: Check Balance

def check_balance(data):

    print("\nAccount Holder:", data["name"])
    print("Your Balance: Rs.", data["balance"])


# Function 4: Deposit Money

def deposit_money(data):

    amount = float(input("Enter Deposit Amount: "))

    if amount > 0:

        data["balance"] = data["balance"] + amount

        transaction = {
            "type": "Deposit",
            "amount": amount
        }

        data["transactions"].append(transaction)

        save_data(data)

        print("Money Deposited Successfully!")
        print("Updated Balance: Rs.", data["balance"])

    else:
        print("Invalid Amount!")


# Function 5: Withdraw Money

def withdraw_money(data):

    amount = float(input("Enter Withdrawal Amount: "))

    if amount > 0:

        if amount <= data["balance"]:

            data["balance"] = data["balance"] - amount

            transaction = {
                "type": "Withdrawal",
                "amount": amount
            }

            data["transactions"].append(transaction)

            save_data(data)

            print("Withdrawal Successful!")
            print("Updated Balance: Rs.", data["balance"])

        else:
            print("Insufficient Balance!")

    else:
        print("Invalid Amount!")


# Function 6: Mini Statement

def mini_statement(data):

    print("\n===== MINI STATEMENT =====")

    if len(data["transactions"]) == 0:

        print("No Transactions Found!")

    else:

        for transaction in data["transactions"]:

            print(
                transaction["type"],
                ": Rs.",
                transaction["amount"]
            )


# Main Program

try:

    data = load_data()

    print("===== WELCOME TO PYTHON ATM =====")

    user_pin = int(input("Enter your PIN: "))

    if user_pin == data["pin"]:

        print("\nLogin Successful!")

        while True:

            print("\n1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Mini Statement")
            print("5. Exit")

            choice = int(input("\nEnter your choice: "))

            if choice == 1:

                check_balance(data)

            elif choice == 2:

                deposit_money(data)

            elif choice == 3:

                withdraw_money(data)

            elif choice == 4:

                mini_statement(data)

            elif choice == 5:

                print("Thank You for Using Python ATM!")
                break

            else:

                print("Invalid Choice!")

    else:

        print("Incorrect PIN! Access Denied.")

except FileNotFoundError:

    print("ATM Data File Not Found!")

except ValueError:

    print("Please Enter Valid Numeric Input!")