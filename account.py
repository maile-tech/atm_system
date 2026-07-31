"""
Account management module for the ATM system. 
"""
import csv
import hashlib
import os
import random

class Account:
    """
    Represents a bank account and handles account operations.
    """
    FILE_NAME = "account_balances.txt"
    
    def __init__(self):
        """
        Create the account file if it does not exist.
        """
        self.create_file()
    def create_file(self):
        """
        Create the account storage file and header row.
        """
        if not os.path.exists(self.FILE_NAME):
            with open(
                self.FILE_NAME,
                "w",
                newline=""
            ) as file:
                writer = csv.writer(file)
                writer.writerow(
                    [
                        "account_number",
                        "phone_number",
                        "pin_hash",
                        "balance"
                    ]
                )
    
    def hash_pin(self, pin):
        """
        Hash a PIN using SHA-256.
        
        SHA-256 is chosen because it is secure,
        widely trusted and recommended for 
        password storage over MD5 and SHA-1.
        """
        return hashlib.sha256(
            pin.encode()
        ).hexdigest()
    def account_exists(self, account_number):
        """
        Check if an account number exists.
        """
        with open(
            self.FILE_NAME,
            "r"
        ) as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["account_number"]
                    == account_number
                ):
                    return True 
        return False
    def phone_exists(self, phone_number):
        """
        Check whether a phone number alredy exists.
        """
        with open(
            self.FILE_NAME,
            "r"
        )as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["phone_number"]
                    == phone_number
                ):
                    return True
        return False
    def generate_account_number(self):
        """
        Generate a unique 8-digit account number.
        """
        while True:
            account_number = str(
                random.randint(
                    10000000,
                    99999999
                )
            )
            if not self.account_exists(
                account_number
            ):
                return account_number
    def register_account(
        self,
        phone_number,
        pin
    ):
        """
        Register a new account.
        """
        account_number = (
            self.generate_account_number()
        )
        hashed_pin = self.hash_pin(pin)
        with open(
            self.FILE_NAME,
            "a",
            newline=""
        )as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    account_number,
                    phone_number,
                    hashed_pin,
                    0.00
                ]
            )
        return account_number
    def login(
        self,
        phone_number,
        pin
    ):
        """
        Verify login credentials.
        """
        hashed_pin = self.hash_pin(pin)
        with open(
            self.FILE_NAME,
            "r"
        ) as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["phone_number"]
                    == phone_number
                    and
                    row["pin_hash"]
                    == hashed_pin
                ):
                    return row
                
        return None
    def get_account_by_phone(
        self,
        phone_number
    ):
        """
        Retrieve an account by phone number.
        """
        with open(
            self.FILE_NAME,
            "r"
        )as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["phone_number"]
                    == phone_number
                ):
                    return row
        return None
    def get_account_by_number(
        self,
        account_number
    ):
        """
        Retrieve an account by account number.
        """
        with open(
            self.FILE_NAME,
            "r"
        ) as file:
            reader = csv.DictReader(file)
            for row in reader:
                if(
                    row["account_number"]
                    == account_number
                ):
                    return row
        return None
    def update_balance(
        self,
        phone_number,
        new_balance
    ):
        """
        Update a user's balance.
        """
        accounts = []
        with open(
            self.FILE_NAME,
            "r"
        ) as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["phone_number"]
                    == phone_number
                ):
                    row["balance"] = (
                        f"{new_balance:2f}"
                    )
                    accounts.append(row)
        with open(
            self.FILE_NAME,
            "w",
            newline=""
        ) as file:
            fieldnames = [
                "account_number",
                "phone_number",
                "pin_hash",
                "balance"
            ] 
            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )   
            writer.writeheader()
            writer.writerows(accounts)
    def transfer_funds(
        self,
        sender_phone,
        recipient_account,
        amount
    ):
        """
        Transfer money between account.
        """
        accounts = []
        sender_balance = False
        recipient_found = False
        
        sender_balance =0.0
        with open(
            self.FILE_NAME,
            "r"
        ) as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["phone_number"]
                    == sender_phone
                ):
                    sender_found = True
                    sender_balance = float(
                        row["balance"]
                    )
                    if sender_balance < amount:
                        return False
                    row["balance"] = (
                        f"{sender_balance - amount:.2f}"
                    )
                if (
                    row["account_number"]
                    == recipient_account
                ):
                    recipient_found = True
                    recipient_balance = float(
                        row["balance"]
                    )
                    row["balance"] = (
                        f"{recipient_balance + amount:.2f}"
                    )
                accounts.append(row)
        if not (
            sender_found
            and recipient_found
        ):
            return False
        with open(
            self.FILE_NAME,
            "w",
            newline=""
        ) as file:
            fieldnames =[
                "account_number",
                "phone_number",
                "pin_hash",
                "balance"
            ]
            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )
            writer.writeheader()
            writer.writerows(accounts)
        return True