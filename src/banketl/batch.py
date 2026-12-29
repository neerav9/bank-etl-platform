
from datetime import date
from uuid import uuid4


def create_batch():

    ingestion_date = date.today().isoformat()

    batch_id = (
        f"BATCH_{ingestion_date.replace('-', '')}_"
        f"{uuid4().hex[:6].upper()}"
    )

    return {
        "batch_id": batch_id,
        "ingestion_date": ingestion_date,
        "status": "GENERATED"
    }
