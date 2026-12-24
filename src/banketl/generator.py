
import random
from datetime import date, datetime, timedelta


# ------------------------------
# Configuration
# ------------------------------

FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Arjun", "Sai",
    "Rahul", "Rohan", "Karthik", "Krishna", "Varun",
    "Ishaan", "Akhil", "Nikhil", "Ravi", "Siddharth",
    "Ananya", "Priya", "Sneha", "Diya", "Aadhya",
    "Kavya", "Meera", "Saanvi", "Ishita", "Pooja",
    "Neha", "Anjali", "Divya", "Shreya", "Keerthi",
    "Swathi", "Lakshmi", "Tanvi", "Riya", "Nandini",
    "Harsha", "Manish", "Abhishek", "Vikram", "Sanjay",
    "Deepak", "Pranav", "Varsha", "Pallavi", "Akshara"
]

LAST_NAMES = [
    "Sharma", "Reddy", "Patel", "Kumar", "Rao",
    "Verma", "Singh", "Gupta", "Mehta", "Nair",
    "Iyer", "Chowdary", "Naidu", "Desai", "Joshi",
    "Mishra", "Agarwal", "Kulkarni", "Kapoor", "Malhotra",
    "Shetty", "Menon", "Pillai", "Goud", "Yadav",
    "Chandra", "Saxena", "Das", "Banerjee", "Mukherjee",
    "Rathore", "Thakur", "Bose", "Srinivas", "Raju",
    "Murthy", "Hegde", "Bhat", "Khan", "Ansari"
]

CITIES = [
    "Hyderabad", "Secunderabad", "Bengaluru", "Chennai",
    "Mumbai", "Pune", "Delhi", "New Delhi", "Kolkata",
    "Ahmedabad", "Jaipur", "Lucknow", "Kanpur", "Nagpur",
    "Visakhapatnam", "Vijayawada", "Warangal", "Tirupati",
    "Kochi", "Thiruvananthapuram", "Coimbatore", "Mysuru",
    "Mangaluru", "Indore", "Bhopal", "Surat", "Vadodara",
    "Patna", "Bhubaneswar", "Guwahati", "Chandigarh",
    "Gurugram", "Noida", "Nashik", "Madurai", "Rajahmundry"
]

CUSTOMER_SEGMENTS = ["RETAIL", "PREMIUM", "BUSINESS"]

KYC_STATUSES = ["VERIFIED", "PENDING", "REJECTED"]

ACCOUNT_TYPES = [
    "SAVINGS",
    "CURRENT",
    "SALARY",
    "FIXED_DEPOSIT"
]

BALANCE_RANGES = {
    "SAVINGS": (500, 500000),
    "CURRENT": (5000, 2000000),
    "SALARY": (1000, 300000),
    "FIXED_DEPOSIT": (10000, 1000000)
}


# ------------------------------
# Customer generation
# ------------------------------

def calculate_age(dob):
    today = date.today()

    age = today.year - dob.year

    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    return age


def generate_date_of_birth(rng):
    minimum_days = 18 * 365
    maximum_days = 70 * 365

    random_days = rng.randint(minimum_days, maximum_days)

    return date.today() - timedelta(days=random_days)


def generate_customers(n, rng):
    customers = []

    for i in range(n):
        dob = generate_date_of_birth(rng)

        customer_details = {
            "customer_id": f"CUST{i + 1:04d}",
            "full_name": f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}",
            "city": rng.choice(CITIES),
            "customer_segment": rng.choice(CUSTOMER_SEGMENTS),
            "kyc_status": rng.choice(KYC_STATUSES),
            "dob": dob.isoformat(),
            "age": calculate_age(dob)
        }

        customers.append(customer_details)

    return customers


# ------------------------------
# Account generation
# ------------------------------

def generate_opening_date(customer, rng):
    today = date.today()

    dob = date.fromisoformat(customer["dob"])

    earliest_date = dob + timedelta(days=18 * 365)

    max_days = (today - earliest_date).days

    random_days = rng.randint(0, max_days)

    opening_date = today - timedelta(days=random_days)

    return opening_date.isoformat()


def generate_account_type_amount_details(rng):
    account_type = rng.choice(ACCOUNT_TYPES)

    minimum, maximum = BALANCE_RANGES[account_type]

    balance = round(rng.uniform(minimum, maximum), 2)

    return {
        "account_type": account_type,
        "balance": balance
    }


def generate_accounts(customers, rng):
    all_accounts = []

    account_counter = 1

    for customer in customers:

        number_of_accounts = rng.randint(1, 3)

        for i in range(number_of_accounts):

            account_info = generate_account_type_amount_details(rng)

            account_details = {
                "account_id": f"ACC{account_counter:04d}",
                "customer_id": customer["customer_id"],
                "account_type": account_info["account_type"],
                "balance": account_info["balance"],
                "opening_date": generate_opening_date(customer, rng),
                "account_status": "ACTIVE"
            }

            all_accounts.append(account_details)

            account_counter += 1

    return all_accounts
def generate_transactions(accounts, rng):

    transactions = []
    transaction_counter = 1

    transaction_types = ["CREDIT", "DEBIT"]
    transaction_statuses = ["SUCCESS", "FAILED", "PENDING"]

    current_datetime = datetime.now()

    for account in accounts:

        number_of_transactions = rng.randint(5, 20)

        opening_datetime = datetime.fromisoformat(
            account["opening_date"]
        )

        max_seconds = int(
            (current_datetime - opening_datetime).total_seconds()
        )

        for _ in range(number_of_transactions):

            random_seconds = rng.randint(0, max_seconds)

            transaction_datetime = (
                opening_datetime + timedelta(seconds=random_seconds)
            )

            transaction = {
                "transaction_id": f"TXN{transaction_counter:06d}",
                "account_id": account["account_id"],
                "transaction_type": rng.choice(transaction_types),
                "amount": round(rng.uniform(100, 50000), 2),
                "transaction_timestamp": transaction_datetime.isoformat(),
                "transaction_status": rng.choice(transaction_statuses)
            }

            transactions.append(transaction)
            transaction_counter += 1

    return transactions
