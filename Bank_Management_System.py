class BankAccount:

    def __init__(self, account_number, name, balance=0):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
            print("Updated Balance:", self.balance)
        else:
            print("Please enter a valid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Please enter a valid amount.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print("Withdrawal successful!")
            print("Remaining Balance:", self.balance)

    def check_balance(self):
        print("Account Balance:", self.balance)

    def display_details(self):
        print("\n----- Account Details -----")
        print("Account Number:", self.account_number)
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


class BankManagementSystem:

    def __init__(self):
        self.accounts = {}
        self.next_account_number = 1001

    def create_account(self):
        name = input("Enter account holder name: ")

        account = BankAccount(
            self.next_account_number,
            name
        )

        self.accounts[self.next_account_number] = account

        print("\nAccount created successfully!")
        print("Your Account Number:", self.next_account_number)

        self.next_account_number += 1

    def find_account(self):
        try:
            account_number = int(input("Enter account number: "))

            if account_number in self.accounts:
                return self.accounts[account_number]
            else:
                print("Account not found!")
                return None

        except ValueError:
            print("Please enter a valid account number.")
            return None

    def deposit_money(self):
        account = self.find_account()

        if account:
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            except ValueError:
                print("Please enter a valid amount.")

    def withdraw_money(self):
        account = self.find_account()

        if account:
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            except ValueError:
                print("Please enter a valid amount.")

    def check_balance(self):
        account = self.find_account()

        if account:
            account.check_balance()

    def display_account(self):
        account = self.find_account()

        if account:
            account.display_details()

    def display_all_accounts(self):
        if not self.accounts:
            print("No accounts available.")
        else:
            for account in self.accounts.values():
                account.display_details()


def main():

    bank = BankManagementSystem()

    while True:
        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Display Account Details")
        print("6. Display All Accounts")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                bank.create_account()

            elif choice == 2:
                bank.deposit_money()

            elif choice == 3:
                bank.withdraw_money()

            elif choice == 4:
                bank.check_balance()

            elif choice == 5:
                bank.display_account()

            elif choice == 6:
                bank.display_all_accounts()

            elif choice == 7:
                print("Thank you for using our Bank Management System!")
                break

            else:
                print("Invalid choice! Please select 1 to 7.")

        except ValueError:
            print("Please enter a valid menu choice.")


if __name__ == "__main__":
    main()