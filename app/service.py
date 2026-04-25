import logging
import uuid

from entities import NotificationRecord, Status
from provider import send_notification

logger = logging.getLogger(__name__)


class NotificationService:
    def __init__(self):
        self._data: dict[str, NotificationRecord] = {}

    async def create(self, to: str, message: str, type: str) -> NotificationRecord:
        record = NotificationRecord(
            id=str(uuid.uuid4()),
            to=to,
            message=message,
            type=type
        )
        self._data[record.id] = record
        return record

    async def get(self, id: str) -> NotificationRecord | None:
        return self._data.get(id)

    async def update_status(self, id: str, status: Status) -> None:
        if id in self._data:
            self._data[id].status = status

    async def process(self, id: str) -> None:
        record = self._data.get(id)
        if not record:
            return

        record.status = Status.PROCESSING
        try:
            response = await send_notification(
                to=record.to,
                message=record.message,
                type=record.type
            )
            if response.status_code == 200:
                record.status = Status.SENT
                logger.info(f"Notification {id} sent successfully")
            else:
                record.status = Status.FAILED
                logger.warning(f"Notification {id} failed with status {response.status_code}")
        except Exception as e:
            record.status = Status.FAILED
            logger.warning(f"Notification {id} failed with exception {e}")


service = NotificationService()
