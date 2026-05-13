from Account import Account


class SavingAccount(Account):
    def __init__(self, owner, balance: int = 0, interest_rate: float = 0.02, withdrawal_limit: int = 100):
        # Initialize the parent Account class
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
        # 1) Add the withdraw limit attribute
        self.withdrawal_limit = withdrawal_limit

    def apply_interest(self):
        interest = self.get_balance() * self.interest_rate
        self.deposit(interest)
        print(f'Interest: {interest} Applied')

    # 2) Override withdrawal behavior with the $100 limit check
    def withdraw(self, amount):
        current_balance = self.get_balance()

        if amount > self.withdrawal_limit:
            print(f"Error: Withdrawal amount ${amount} exceeds the limit of ${self.withdrawal_limit}")
        elif amount > current_balance:
            print(f"Error: Insufficient funds. Balance is ${current_balance}")
        elif amount <= 0:
            print("Error: Withdrawal amount must be positive.")
        else:
            # Fixing the 'deposit' glitch from image_2.png
            # We access the mangled private attribute from the parent class
            self._Account__balance -= amount
            print(f'Withdrawn: ${amount}. Remaining balance: ${self.get_balance()}')


# --- Test Script ---
print("--- Saving Account Test ---")
# Creating an account with $1000 and a $100 limit
savings = SavingAccount(owner="Skipper", balance=1000, interest_rate=0.02, withdrawal_limit=100)

# This will fail (Exceeds $100 limit)
savings.withdraw(150)

# This will work (Under $100 limit)
savings.withdraw(50)
