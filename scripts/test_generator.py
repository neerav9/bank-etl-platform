import random
from banketl.generator import generate_customers

rng = random.Random(10)

customers = generate_customers(100, rng)

customer_ids = [c["customer_id"] for c in customers]
ages = [c["age"] for c in customers]

print(customers[:2])
print("Total customers:", len(customers))
print("Unique IDs:", len(set(customer_ids)))
print("Age range:", min(ages), max(ages))