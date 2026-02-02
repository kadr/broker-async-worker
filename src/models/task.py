from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Base, DateMixin


class Task(Base, DateMixin):
    __tablename__ = "tasks"
    __mapper_args__ = {"eager_defaults": True}

    payload: Mapped[str] = mapped_column(String(1024), nullable=True)
    status: Mapped[str] = mapped_column(String(64), nullable=False)
    result: Mapped[str] = mapped_column(String(1024), nullable=True)
