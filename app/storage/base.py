# app/storage/base.py
from abc import ABC, abstractmethod
from typing import Dict, Any


class RawEventStore(ABC):

    @abstractmethod
    async def write(
        self,
        tenant_id: str,
        batch_id: str,
        payload: Dict[str, Any]
    ) -> None:
        pass
