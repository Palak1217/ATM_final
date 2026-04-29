class Bank:
    # static properties
    bname = "PNB"
    branch = 'Khn'

    def __init__(self, name, age, balance):
        self.name = name
        self.age = age
        self.bal = balance
        self.transactions = []   # ✅ added

    # display details
    def display(self):
        print(f"\nName: {self.name}")
        print(f"Age: {self.age}")
        print(f"Balance: ₹{self.bal}")

    # change age
    def change_age(self, nw_age):
        self.age = nw_age

    # static method
    @staticmethod
    def is_valid(amount):
        return amount > 0

    # deposit
    def deposit(self, amount):
        if self.is_valid(amount):
            self.bal += amount
            self.transactions.append(f"Deposited ₹{amount}")
            print("✅ Amount deposited successfully!")
        else:
            print("❌ Invalid amount!")

    # withdraw (✅ added)
    def withdraw(self, amount):
        if not self.is_valid(amount):
            print("❌ Invalid amount!")
        elif amount > self.bal:
            print("❌ Insufficient balance!")
        else:
            self.bal -= amount
            self.transactions.append(f"Withdrew ₹{amount}")
            print("✅ Please collect your cash")

    # statement (✅ added)
    def statement(self):
        print("\n📄 Transaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for t in self.transactions:
                print("•", t)

    # class method
    @classmethod
    def change_bdetails(cls, nw_branch):
        cls.branch = nw_branch

    @classmethod
    def bank_details(cls):
        print(f"\n🏦 Bank: {cls.bname}")
        print(f"Branch: {cls.branch}")


# ---------------- MENU SYSTEM ---------------- #

def main():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    balance = float(input("Enter initial balance: ₹"))

    user = Bank(name, age, balance)

    while True:
        print("\n====== 🏦 ATM MENU ======")
        print("1. Display Details")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Statement")
        print("5. Bank Details")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            user.display()

        elif choice == "2":
            amt = float(input("Enter amount to deposit: ₹"))
            user.deposit(amt)

        elif choice == "3":
            amt = float(input("Enter amount to withdraw: ₹"))
            user.withdraw(amt)

        elif choice == "4":
            user.statement()

        elif choice == "5":
            Bank.bank_details()

        elif choice == "6":
            print("👋 Thank you for using ATM!")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()