class BankAcc:
    def __init__(self):
        self.balance = 0.0
        print("\n--- Welcome to Machine B ---")

    def deposit(self):
        amount = float(input("Please enter deposit amount: "))
        if amount > 0:
            self.balance += amount
            print(f"Successfully deposited {amount}. Your current balance is: {self.balance}")
        else:
            print("Invalid amount! Deposit must be greater than zero.")

    def withdraw(self):
        amount = float(input("Please enter withdrawal amount: "))
        if amount <= 0:
            print("Invalid amount! Withdrawal must be greater than zero.")
        elif self.balance >= amount:
            self.balance -= amount
            print(f"You withdrew: {amount}. Remaining balance: {self.balance}")
        else:
            print(f"Insufficient balance! Your current balance is only: {self.balance}")

    def check_balance(self):
        print(f"Your current balance is: {self.balance}")


# ================= برنامج التشغيل (Main Execution) =================
if __name__ == "__main__":
    account = BankAcc()
    
    while True:
        print("\nChoose an option:")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            account.deposit()
        elif choice == '2':
            account.withdraw()
        elif choice == '3':
            account.check_balance()
        elif choice == '4':
            print("Thank you for using Machine B. Goodbye!")
            break
        else:
            print("Invalid choice! Please select 1, 2, 3, or 4.")



            111