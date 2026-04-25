from dataclasses import dataclass
from enum import StrEnum


class Status(StrEnum):
    QUEUED = "queued"
    PROCESSING = "processing"
    SENT = "sent"
    FAILED = "failed"


@dataclass
class NotificationRecord:
    id: str
    to: str
    message: str
    type: str
    status: Status = Status.QUEUED
