# Line 1: Create a blueprint (Class) named MCABank to hold account data and rules together.
class MCABank:

    # Line 2: Constructor (__init__) runs automatically when a new bank account is opened.
    def __init__(self, student_name, opening_balance):
        # Line 3: PUBLIC attribute — anyone outside the class can view the student's name.
        self.student_name = student_name
        # Line 4: PRIVATE attribute (starts with __) — hidden inside the class so outsiders can't edit it directly.
        self.__balance = opening_balance

    # Line 5: SETTER method — a safe door to ADD money after checking a rule (indented inside MCABank).
    def deposit(self, amount):
        # Line 6: Rule check — only allow positive money greater than 0.
        if amount > 0:
            # Line 7: Since we are INSIDE the class, we can safely update self.__balance.
            self.__balance = self.__balance + amount
            print(f"MCA Bank: Deposited Rs.{amount} for {self.student_name}.")
        else:
            # Line 8: Block negative or zero deposits!
            print("MCA Bank Error: Please enter a positive amount!")

    # Line 9: GETTER method — a safe glass window to VIEW the private balance (indented inside MCABank).
    def get_balance(self):
        # Line 10: Return the hidden balance without letting outsiders edit it directly.
        return self.__balance


# --- TESTING OUR ENCAPSULATED MCABank CLASS ---

# Line 11: Create an account object for Rohan with an opening balance of Rs.500.
account = MCABank("Rohan", 500)

# Line 12: Print the public name directly (allowed because student_name is public).
print("Account Holder:", account.student_name)

# Line 13: Deposit Rs.200 using our safe setter method.
account.deposit(200)

# Line 14: Try to deposit -100 (MCA Bank's rule blocks this!).
account.deposit(-100)

# Line 15: Check the balance safely using the getter method.
print("Current MCA Bank Balance: Rs.", account.get_balance())
