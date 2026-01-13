# app/storage/mock_blob.py
import json
import logging

logger = logging.getLogger("raw-writer")


class MockRawEventStore:
    async def write(self, tenant_id, batch_id, payload):
        logger.info(
            "MOCK BLOB WRITE",
            extra={
                "tenant_id": tenant_id,
                "batch_id": batch_id,
                "size": len(json.dumps(payload))
            }
        )
