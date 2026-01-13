# app/storage/blob.py
import json
from datetime import datetime
from azure.storage.blob.aio import BlobServiceClient
from app.settings import settings


class AzureBlobRawEventStore:
    def __init__(self):
        self.client = BlobServiceClient.from_connection_string(
            settings.BLOB_CONNECTION_STRING
        )
        self.container = settings.BLOB_CONTAINER_NAME

    async def write(self, tenant_id: str, batch_id: str, payload: dict):
        date = datetime.utcnow().strftime("%Y-%m-%d")
        hour = datetime.utcnow().strftime("%H")

        blob_path = (
            f"tenant_id={tenant_id}/"
            f"date={date}/"
            f"hour={hour}/"
            f"batch_{batch_id}.json"
        )

        container_client = self.client.get_container_client(self.container)
        blob_client = container_client.get_blob_client(blob_path)

        data = json.dumps(payload).encode("utf-8")

        await blob_client.upload_blob(
            data,
            overwrite=False  # IMMUTABILITY
        )
