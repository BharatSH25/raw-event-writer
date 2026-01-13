# app/main.py
import asyncio
import logging
from app.settings import settings
from app.consumer.service_bus import ServiceBusConsumer
from app.storage.blob import AzureBlobRawEventStore
from app.storage.mock_blob import MockRawEventStore

logging.basicConfig(level=logging.INFO)


async def main():
    if settings.ENV == "prod":
        store = AzureBlobRawEventStore()
    else:
        store = MockRawEventStore()

    consumer = ServiceBusConsumer(store)
    await consumer.run()


if __name__ == "__main__":
    asyncio.run(main())
