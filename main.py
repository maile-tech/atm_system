"""
Main ATM system program.
"""

import csv
import os
from datetime import datetime

from account import Account
from transaction import Transaction

def create_log_file():
    """
    Create log file if it does not exist.
    """
    if not os.path.exists("log.txt"):
        
        with open(
            "log.txt",
            "w",
            newline=""
        ) as file:
            
            writer = csv.writer(file)
            
            writer.writerow(
                ["timestamp",
                 "phone_number",
                 "event"
                ]
            )
def write_log(
    phone_number,
    event
):
    """
    Record system events.
    """
    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
        
    with open(
        "log.txt",
        "a",
        newline=""
    ) as file:
            
        writer = csv.writer(file)
            
        writer.writerow(
            [
                timestamp,
                phone_number,
                event
            ]
        )
            
def transaction_menu(
    account_manager,
    transaction_manager,
    user
):
    """
    Logged-in transaction menu.
    """
    while True:
            
        user = account_manager.get_account_by_phone(
            user["phone_number"]
        )
            
        balance = float(
            user["balance"]
        )
            
        print("\n--- Main Menu ---")
        print("1. Withdraw")
        print("2. Deposit")
        print("3. Transfer (EFT)")
        print("4. View Statement")
        print("5. Logout\n")
            
        choice = input(
            "Select an option: "
        )
            
        if choice == "1":
                
            try:
                amount = float(
                    input(
                        "Amount to withdraw: R"
                    )
                )
                    
                if amount <= 0:
                    print(
                        "Amount must be greater "
                        "than zero."
                    )
                    continue
                    
                new_balance = (
                    transaction_manager.withdraw(
                        balance,
                        amount
                    )
                )
                    
                if new_balance is None:
                        
                    print(
                        "Insufficient funds."
                    )
                        
                    continue
                account_manager.update_balance(
                    user["phone_number"],
                    new_balance
                )
                    
                transaction_manager.record_withdrawal(
                    user["phone_number"],
                    amount,
                    new_balance
                )
                    
                print(
                    f"Withdrawal successful. "
                    f"Balance: "
                    f"R{new_balance:.2f}"
                )
                
            except ValueError:
                    
                print(
                    "Invalid amount."
                )
                    
        elif choice == "2":
                
            try:
                amount = float(
                    input(
                        "Amount to deposit: R"
                    )
                )
                if amount <= 0:
                        
                    print(
                        "Amount must be greater "
                        "than zero."
                    )
                    continue
                    
                new_balance = (
                    transaction_manager.deposit(
                        balance,
                        amount
                    )
                )
                account_manager.update_balance(
                    user["phone_number"],
                    new_balance
                )
                    
                transaction_manager.record_deposit(
                    user["phone_number"],
                    amount,
                    new_balance
                )
                    
                print(
                    f"Deposit successful. "
                    f"New Balance: "
                    f"R{new_balance:.2f}"
                )
            except ValueError:
                    
                print(
                    "Invalid amount."
                )
                    
        elif choice == "3":
                
            print(
                "\n--- EFT Transfer ---"
            )
            
            destination = input(
                "Enter recipient account "
                "number (8 digits): "
            )
                
            if not(
                destination.isdigit()
                and len(destination) == 8
            ):
                    
                print(
                    "Error: Account number must "
                    "be exactly 8 digits."
                )
                continue
            recipient = (
                account_manager
                .get_account_by_number(
                    destination
                )
            )
                
            if recipient is None:
                    
                print(
                    "Error: Account not found. "
                    "Please check the account number "
                    "and try again."
                )
                
                continue
                
            if (
                recipient["account_number"]
                ==
                user["account_number"]
            ):
                    
                print(
                    "You cannot transfer "
                    "to your own account."
                )
                
                continue
                
            try:
                    
                amount = float(
                    input(
                        "Amount to transfer: R"
                    )
                )
                    
                if amount <= 0:
                        
                    print(
                        "Amount must be "
                        "greater than zero."
                    )
                    
                    continue
                    
                if amount > balance:
                        
                    print(
                        "Insufficient funds."
                    )
                    
                    continue
                
                success = (
                    account_manager
                    .transfer_funds(
                        user["phone_number"],
                        destination,
                        amount
                    )
                )
                    
                if not success: 
                        
                    print(
                        "Transfer failed."
                    )
                    
                    continue
                
                sender = (
                    account_manager
                    .get_account_by_phone(
                        user["phone_number"]
                    )
                )
                    
                recipient = (
                    account_manager
                    .get_account_by_number(
                        destination
                    )
                )
                    
                transaction_manager.record_eft_out(
                    user["phone_number"],
                    amount,
                    float(
                        sender["balance"]
                    )
                )
                    
                transaction_manager.record_eft_in(
                    recipient["phone_number"],
                    amount,
                    float(
                        recipient["balance"]
                    )
                )
                    
                print(
                    f"Transfer successful. "
                    f"R{amount:.2f} sent to account {destination}."
                )
                    
                print(
                    f"Your new balance: "
                    f"R{float(sender['balance']):.2f}"
                )
             
            except ValueError:
                    
                print(
                    "Invalid amount."
                ) 
                    
        elif choice == "4":
                
            transaction_manager.view_statement(
                user["phone_number"]
            )
        elif choice == "5":
            
            print(
                "Logged out. "
                "Stay safe."
            )
            
            break
            
        else:
            
            print(
                "Invalid option."
            )
            
def main():
    """
    Main program loop.
    """
    account_manager = Account()
    transaction_manager = Transaction()
        
    create_log_file()
        
    while True:
            
        print("\n============================")
        print("   Welcome to Pybank ATM")
        print("============================")
        print("1. Register")
        print("2. Login")
        print("3. Exit\n")
            
        choice = input(
            "Select an option: "
        )
            
        if choice == "1":
            
            print(
                "\n--- Account Registration ---"
            )
            phone_number = input(
                "Enter your phone number"
                "(10 digits): "
            )
               
            if not (
                phone_number.isdigit()
                and len(phone_number) == 10
            ):
                print(
                    "Phone number must "
                    "be exactly 10 digits."
                )
                
                continue
                
            if account_manager.phone_exists(
                    phone_number
            ):
                print(
                    "Phone number already "
                    "registered."
                )
                    
                continue
            
            pin = input(
                "Create a PIN "
                "(4-5 digits): "
            )
            
            if not (
                pin.isdigit()
                and len(pin) in [4, 5]
            ):
                
                print(
                    "PIN must be "
                    "4 or 5 digits."
                )
                
                continue
                
            confirm_pin = input(
                "Confirm PIN: "
            )
            
            if pin != confirm_pin:
               
                print(
                    "PINs do not match."
                )
                
                continue
                
            account_number = (
                account_manager
                .register_account(
                    phone_number,
                    pin
                )
            )
            
            write_log(
                phone_number,
                "REGISTERED"
            )
            
            print(
                "Registration successful."
            )
            
            print(
                f"Your account number "
                f"is: {account_number}"
            )
            
            print(
                "Please save this number. " 
                "You will need it to receive transfers."
            )
        
        elif choice == "2":
        
            attempts = 0
            
            while attempts < 3:
                
                print(
                    "\n--- Login ---"
                ) 
                
                phone_number = input(
                    "Phone number: "
                )
                
                pin = input(
                    "PIN: "
                )
                
                user = (
                    account_manager.login(
                        phone_number,
                        pin
                    )
                )
                if user:
                    write_log(
                        phone_number,
                        "LOGIN_SUCCESS"
                    )
                    
                    print(
                        "\nLogin successful. Welcome back."
                    )
                    
                    transaction_menu(
                        account_manager,
                        transaction_manager,
                        user
                    )
                    
                    break
                    
                attempts += 1
                
                write_log(
                    phone_number,
                    "LOGIN_FAILED"
                )
                
                print(
                    f"Invalid login. "
                    f"Attempts remaining: "
                    f"{3 - attempts}"
                )
            
            if attempts == 3:
            
                print(
                    "\nToo many failed "
                    "attempts."
                )
                
        elif choice == "3":
            
            print(
                "Thank you for using "
                "Pybank ATM."
            )
            
            break
            
        else:
            print(
                "Invalid option."
            )
if __name__ == "__main__":
    main()