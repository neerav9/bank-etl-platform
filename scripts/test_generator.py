
import random

from banketl.generator import generate_customers, generate_accounts, generate_transactions

rng = random.Random(10)

customers = generate_customers(100, rng)
accounts = generate_accounts(customers, rng)
transactions = generate_transactions(accounts, rng)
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
transaction_ids = [t["transaction_id"] for t in transactions]

print("\nTotal transactions:", len(transactions))
print("Unique transaction IDs:", len(set(transaction_ids)))

print(
    "Every transaction references an existing account:",
    all(
        t["account_id"] in set(account_ids)
        for t in transactions
    )
)

print("\nFirst 5 transactions:")

for transaction in transactions[:5]:
    print(transaction)
from datetime import datetime

print(
    "All transaction amounts are positive:",
    all(t["amount"] > 0 for t in transactions)
)

print(
    "All transaction statuses are valid:",
    all(
        t["transaction_status"] in ["SUCCESS", "FAILED", "PENDING"]
        for t in transactions
    )
)

print(
    "All transaction timestamps are valid:",
    all(
        datetime.fromisoformat(t["transaction_timestamp"]) <= datetime.now()
        for t in transactions
    )
)
