
import csv

import json


def write_manifest(batch, datasets, file_path):

    manifest = {
        "batch_id": batch["batch_id"],
        "ingestion_date": batch["ingestion_date"],
        "status": "GENERATED",
        "datasets": datasets
    }

    with open(file_path, mode="w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)


def write_csv(data, file_path):

    if not data:
        raise ValueError("Cannot write an empty dataset.")

    fieldnames = data[0].keys()

    with open(file_path, mode="w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)

import json


def write_jsonl(data, file_path):

    if not data:
        raise ValueError("Cannot write an empty dataset.")

    with open(file_path, mode="w", encoding="utf-8") as file:

        for record in data:
            json_line = json.dumps(record)
            file.write(json_line + "\n")
