"""AWS Lambda handler for asynchronous S3 document ingestion."""

from __future__ import annotations

import json
import os
import urllib.parse

import boto3

from src.ingest import ingest_file

s3 = boto3.client("s3")


def lambda_handler(event: dict, context: object) -> dict:
    """Triggered by S3 ObjectCreated events to chunk uploaded PDF/DOCX files."""
    processed = []
    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        key = urllib.parse.unquote_plus(record["s3"]["object"]["key"])
        if not key.lower().endswith((".pdf", ".docx", ".txt", ".md")):
            continue

        obj = s3.get_object(Bucket=bucket, Key=key)
        raw_bytes = obj["Body"].read()
        chunks = ingest_file(raw_bytes, filename=os.path.basename(key))

        out_key = f"processed/{key}.chunks.json"
        payload = [{"chunk_id": c.chunk_id, "source": c.source, "page": c.page, "text": c.text} for c in chunks]
        s3.put_object(
            Bucket=bucket,
            Key=out_key,
            Body=json.dumps(payload).encode("utf-8"),
            ContentType="application/json",
        )
        processed.append({"key": key, "chunks": len(chunks), "output": out_key})

    return {"statusCode": 200, "body": json.dumps({"processed": processed})}
