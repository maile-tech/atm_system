"""
Transaction management module.
"""

import csv
import os
from datetime import datetime

class Transaction:
    """
    Handles all transaction operations.
    """
    FILE_NAME = "transactions.txt"
    
    def __init__ (self):
        """
        Create transaction file if it does not exist.
        """
        self.create_file()
        
    def create_file(self):
        """
        Create transaction file with headers.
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
                        "timestamp",
                        "phone_number",
                        "transaction_type",
                        "amount",
                        "balance"
                    ]
                )
                
    def get_timestamp(self):
        """
        Return the current timestamp.
        """
        return datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        
    def record_transaction(
        self,
        phone_number,
        transaction_type,
        amount,
        balance
    ):
        """
        Save a transaction to file.
        """
        timestamp = self.get_timestamp()
        
        with open(
            self.FILE_NAME,
            "a",
            newline=""
        ) as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    timestamp,
                    phone_number,
                    transaction_type,
                    f"+R{amount:.2f}" if transaction_type in ("DEPOSIT", "EFT IN") else f"-R{amount:.2f}",
                    f"{balance:.2f}"
                ]
            )
            
    def deposit(
        self,
        current_balance,
        amount
    ):
        """
        Calculate deposit.
        """
        return current_balance + amount
    
    def withdraw(
        self,
        current_balance,
        amount
    ):
        """
        Calculate withdrawal.
        """
        if amount > current_balance:
            return None
        return current_balance - amount
    
    def transfer(
        self,
        current_balance,
        amount
    ):
        """
        Calculate transfer deduction.
        """
        if amount > current_balance:
            return None
        return current_balance - amount
    
    def view_statement(
        self,
        phone_number
    ):
        """
        Display transactions belonging to 
        the logged-in user.
        """
        found = False
        
        print("\n--- Statement ---")
        
        with open(
            self.FILE_NAME,
            "r"
        )as file:
            reader = csv.DictReader(file)
            for row in reader:
                if(
                    row["phone_number"]
                    == phone_number
                ):
                    found = True
                    print(
                        f"{row['timestamp']} | "
                        f"{row['transaction_type']} | "
                        f"{row['amount']} | "
                        f"Balance: "
                        f"R{row['balance']}"
                    )
        if not found:
            print(
                "No transactions found."
            )
    
    def record_deposit(
        self,
        phone_number,
        amount,
        balance
    ):
        """
        Record a deposit transaction.
        """
        self.record_transaction(
            phone_number,
            "DEPOSIT",
            amount,
            balance
        )
    def record_withdrawal(
        self,
        phone_number,
        amount,
        balance
    ):
        """
        Record a withdrawal transaction.
        """
        self.record_transaction(
            phone_number,
            "WITHDRAW",
            amount,
            balance
        )
    def record_eft_out(
        self,
        phone_number,
        amount,
        balance
    ):
        """
        Record outgoing EFT.
        """
        self.record_transaction(
            phone_number,
            "EFT OUT",
            amount,
            balance
        )
    def record_eft_in(
        self,
        phone_number,
        amount,
        balance
    ):
        """
        Record incoming EFT.
        """
        self.record_transaction(
            phone_number,
            "EFT IN",
            amount,
            balance
        )