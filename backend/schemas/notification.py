
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class NotificationCreate(BaseModel):
    student_id: int
    notification_title: str
    notification_message: str


class NotificationUpdate(BaseModel):
    notification_title: str | None = None
    notification_message: str | None = None
    is_read: bool | None = None


class NotificationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    notification_id: int
    student_id: int
    notification_title: str
    notification_message: str
    is_read: bool | None
    created_at: datetime | None
