# Custom Exceptions
# Create your own exception by inheriting from Exception.

class InsufficientBalanceError(Exception):
    """Raised when an account has insufficient funds."""
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise InsufficientBalanceError(
                "Insufficient balance for this withdrawal."
            )

        self.balance -= amount
        print(f"Withdrawal successful. Remaining balance: {self.balance}")

account = BankAccount(1000)

try:
    amount = float(input("Enter withdrawal amount: "))
    account.withdraw(amount)

except ValueError as error:
    print("Invalid amount:", error)

except InsufficientBalanceError as error:
    print("Transaction failed:", error)
