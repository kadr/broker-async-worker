import logging

from sqlalchemy import insert, select, desc
from src.models.task import Task
from src.schemas.task import CreateTaskSchema, TaskSchema
from src.services.exceptions import DBException
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from src.database import session_maker

logger = logging.getLogger(__name__)


class TaskService:
    db_session: async_sessionmaker[AsyncSession]

    def __init__(self):
        self.db_session = session_maker

    async def create(self, schema: CreateTaskSchema) -> TaskSchema:
        stmt = insert(Task).values(schema.model_dump(exclude_none=True)).returning(Task)
        async with self.db_session() as session:
            async with session.begin():
                try:
                    result: Task = (await session.execute(stmt)).scalar_one()
                    await session.commit()
                    return TaskSchema.model_validate(result)
                except Exception as err:
                    raise DBException(err)

    async def get_list(self) -> list[TaskSchema]:
        query = select(Task).order_by(desc(Task.id))

        async with self.db_session() as session:
            results: list[Task] = (await session.execute(query)).scalars().all()
            return [TaskSchema.model_validate(t) for t in results]
