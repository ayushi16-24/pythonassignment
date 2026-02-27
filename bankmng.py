from abc import ABC, abstractmethod


# Abstract Base Class
class BankAccount(ABC):
    def __init__(self, acc_no, name, balance):
        self._acc_no = acc_no
        self._name = name
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Amount Deposited: ₹{amount}")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= self._balance and amount > 0:
            self._balance -= amount
            print(f"Amount Withdrawn: ₹{amount}")
        else:
            print("Insufficient or Invalid Balance")

    def show_balance(self):
        print(f"Current Balance: ₹{self._balance}")

    @abstractmethod
    def calculate_interest(self):
        pass


# Savings Account Class
class SavingsAccount(BankAccount):
    def calculate_interest(self):
        interest = self._balance * 0.04
        print(f"Interest Earned: ₹{interest}")
        return interest


# Current Account Class
class CurrentAccount(BankAccount):
    def calculate_interest(self):
        print("No interest for Current Account")
        return 0


# Main Program
def main():
    print("Bank Management System")

    acc1 = SavingsAccount(101, "Ram", 5000)
    acc2 = CurrentAccount(102, "Ajay", 3000)

    print("\nSavings Account Operations")
    acc1.deposit(2000)
    acc1.withdraw(1000)
    acc1.show_balance()
    acc1.calculate_interest()

    print("\nCurrent Account Operations")
    acc2.deposit(1000)
    acc2.withdraw(500)
    acc2.show_balance()
    acc2.calculate_interest()


if __name__ == "__main__":
    main()
