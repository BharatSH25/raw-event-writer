# app/consumer/service_bus.py
import json
import logging
from azure.servicebus.aio import ServiceBusClient
from azure.servicebus import ServiceBusReceiveMode
from app.settings import settings

logger = logging.getLogger("raw-writer")


class ServiceBusConsumer:
    def __init__(self, store):
        self.store = store
        self.client = ServiceBusClient.from_connection_string(
            settings.SERVICE_BUS_CONNECTION_STRING
        )
        self.queue_name = settings.SERVICE_BUS_QUEUE_NAME

    async def run(self):
        async with self.client:
            receiver = self.client.get_queue_receiver(
                queue_name=self.queue_name,
                receive_mode=ServiceBusReceiveMode.PEEK_LOCK
            )

            async with receiver:
                async for message in receiver:
                    try:
                        payload = json.loads(str(message))
                        await self._process_message(payload)
                        await receiver.complete_message(message)

                    except Exception as exc:
                        logger.exception(
                            "raw_write_failed",
                            extra={
                                "error": str(exc),
                                "message_id": message.message_id
                            }
                        )
                        await receiver.abandon_message(message)

    async def _process_message(self, payload: dict):
        tenant_id = payload["tenant_id"]
        batch_id = payload["batch_id"]

        await self.store.write(
            tenant_id=tenant_id,
            batch_id=batch_id,
            payload=payload
        )

        logger.info(
            "raw_event_persisted",
            extra={
                "tenant_id": tenant_id,
                "batch_id": batch_id
            }
        )
