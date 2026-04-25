from typing import Literal

from pydantic import BaseModel


class NotificationCreate(BaseModel):
    to: str
    message: str
    type: Literal["email", "sms", "push"]


class NotificationCreateResponse(BaseModel):
    id: str


class NotificationStatusResponse(BaseModel):
    id: str
    status: Literal["queued", "processing", "sent", "failed"]
