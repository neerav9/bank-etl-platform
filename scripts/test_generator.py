
import random

from banketl.generator import generate_customers, generate_accounts

rng = random.Random(10)

customers = generate_customers(100, rng)
accounts = generate_accounts(customers, rng)

customer_ids = [c["customer_id"] for c in customers]
account_ids = [a["account_id"] for a in accounts]

print("Total customers:", len(customers))
print("Total accounts:", len(accounts))
print("Unique customer IDs:", len(set(customer_ids)))
print("Unique account IDs:", len(set(account_ids)))

print(
    "Every customer has an account:",
    all(
        any(a["customer_id"] == c["customer_id"] for a in accounts)
        for c in customers
    )
)

print("\nFirst customer:", customers[0])
print("\nAccounts belonging to first customer:")

for account in accounts:
    if account["customer_id"] == customers[0]["customer_id"]:
        print(account)
