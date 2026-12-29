from banketl.batch import create_batch

batch = create_batch()

print("Batch ID:", batch["batch_id"])
print("Ingestion Date:", batch["ingestion_date"])
print("Status:", batch["status"])