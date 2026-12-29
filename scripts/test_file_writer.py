
from pathlib import Path
from banketl.batch import create_batch
from banketl.generator import generate_customers, generate_accounts, generate_transactions
from banketl.file_writer import write_csv, write_jsonl, write_manifest
import random

rng = random.Random(10)

customers = generate_customers(100, rng)
accounts = generate_accounts(customers, rng)
transactions = generate_transactions(accounts, rng)
batch = create_batch()
batch_id = batch["batch_id"]
ingestion_date = batch["ingestion_date"]
output_dir = (
    Path("data/source")
    / f"ingestion_date={ingestion_date}"
    / f"batch_id={batch_id}"
)

customers_dir = output_dir / "customers"
accounts_dir = output_dir / "accounts"
transactions_dir = output_dir / "transactions"

customers_dir.mkdir(parents=True, exist_ok=True)
accounts_dir.mkdir(parents=True, exist_ok=True)
transactions_dir.mkdir(parents=True, exist_ok=True)

write_csv(customers, customers_dir / "customers.csv")
write_csv(accounts, accounts_dir / "accounts.csv")
write_jsonl(transactions, transactions_dir / "transactions.jsonl")
datasets = [
    {
        "dataset_name": "customers",
        "file_name": "customers.csv",
        "record_count": len(customers),
        "format": "CSV"
    },
    {
        "dataset_name": "accounts",
        "file_name": "accounts.csv",
        "record_count": len(accounts),
        "format": "CSV"
    },
    {
        "dataset_name": "transactions",
        "file_name": "transactions.jsonl",
        "record_count": len(transactions),
        "format": "JSONL"
    }
]

write_manifest(
    batch,
    datasets,
    output_dir / "manifest.json"
)

print("Batch generated:", batch_id)
print("Source files and manifest generated successfully!")
print("Batch generated:", batch_id)
print("Source files generated successfully!")
