class Category:
    def __init__(self,name):
        self.name = name
        self.ledger = []
    
    def deposit(self,amount,description=''):
        self.ledger.append({
            "amount":amount,
            "description":description
        })

    def withdraw(self,amount,description=''):
        if not self.check_funds(amount):
            return False

        self.ledger.append({
            "amount":-amount,
            "description":description
        })
        return True

    def get_balance(self):
        return sum(item["amount"] for item in self.ledger)

    def transfer(self,amount,transfer_category):
        if not self.check_funds(amount):
            return False

        self.withdraw(amount,f"Transfer to {transfer_category.name}")
        transfer_category.deposit(amount,f"Transfer from {self.name}")
        return True

    def check_funds(self,amount):
        return amount <= self.get_balance()

    def __len__(self):
        return len(self.ledger)

    def __getitem__(self,index):
        return self.ledger[index]

    def __iter__(self):
        return iter(self.ledger)

    def __str__(self):
        title = self.name[:30].center(30,"*")
        output = title + "\n"

        for item in self.ledger:
            description = item["description"][:23]
            amount = f'{item["amount"]:.2f}'[:7]

            output += f"{description:<23}{amount:>7}\n"

        balance = f"Total: {self.get_balance():.2f}"
        output += f"{balance:<30}"

        return output

def create_spend_summary(categories):
    spend_summary = {}
    total_spending = 0

    for category in categories:
        category_spending = 0

        for transaction in category.ledger:
            amount = transaction["amount"]

            if amount< 0:
                category_spending += abs(amount)

        spend_summary[category.name] = category_spending
        total_spending += category_spending

    if total_spending == 0:
        for category_name in spend_summary:
            spend_summary[category_name] = 0.0

        return spend_summary

    for category_name in spend_summary:
        percentage = (
            spend_summary[category_name] / total_spending
        )*100

        spend_summary[category_name] = round(percentage,2)

    return spend_summary

# Testing the code
# 1. Setup categories & test deposits
food = Category("Food")
food.deposit(1000, "initial deposit")
food.deposit(50)  # Default empty description

# 2. Test withdrawals & check_funds
food.withdraw(10.15, "groceries")
food.withdraw(15.89, "restaurant and more food for dessert")
overdraft_attempt = food.withdraw(2000, "expensive dinner")  # Should be False

# 3. Test transfers
clothing = Category("Clothing")
transfer_success = food.transfer(50, clothing)  # Should be True
transfer_fail = clothing.transfer(500, food)    # Should be False

# 4. Additional category & spending for summary testing
clothing.withdraw(25.55)
auto = Category("Auto")
auto.deposit(1000, "initial deposit")
auto.withdraw(15)

# 5. Print verification results
print("--- BOOLEAN & BALANCE CHECKS ---")
print(f"Overdraft prevented: {overdraft_attempt == False}")
print(f"Valid transfer succeeded: {transfer_success == True}")
print(f"Invalid transfer prevented: {transfer_fail == False}")
print(f"Food balance: {food.get_balance():.2f}")
print(f"Clothing balance: {clothing.get_balance():.2f}")
print(f"Auto balance: {auto.get_balance():.2f}\n")

print("--- LEDGER HELPERS CHECK (__len__, __getitem__, __iter__) ---")
print(f"Food transaction count: {len(food)}")
print(f"First Food entry: {food[0]}")
print("All Food amounts:", [item["amount"] for item in food])
print()

print("--- CATEGORY LEDGER PRINT ---")
print(food)
print()
print(clothing)
print()

print("--- SPEND SUMMARY OUTPUT ---")
summary = create_spend_summary([food, clothing, auto])
print(summary)

# 6. Test zero-spending edge case
savings = Category("Savings")
savings.deposit(500, "emergency fund")
print("Zero-spend summary:", create_spend_summary([savings]))
