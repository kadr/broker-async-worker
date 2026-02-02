from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class CreateTaskSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    payload: str = Field(max_length=1024)
    status: str | None = Field(max_length=64, default="pending")
    result: str | None = Field(max_length=1024, default=None)


class TaskSchema(CreateTaskSchema):
    id: int
    created_at: datetime
    updated_at: datetime | None = None
