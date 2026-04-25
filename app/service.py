import uuid

from entities import NotificationRecord, Status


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

service = NotificationService()
