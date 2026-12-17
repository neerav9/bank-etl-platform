
import random
from datetime import date, timedelta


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
