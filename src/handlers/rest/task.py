import logging

from fastapi import APIRouter, status, HTTPException, BackgroundTasks, Depends


from src.schemas.task import CreateTaskSchema, TaskSchema
from src.services.task import TaskService
from src.services.exceptions import DBException
from src.settings import settings
import json
from src.handlers.rest.producer import get_producer


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/tasks", tags=["Задачи"])


@router.post(
    "/",
    response_model=int,
    status_code=status.HTTP_200_OK,
    response_description="Добавить новую задачу",
    response_model_exclude_none=True,
)
async def add(
    schema: CreateTaskSchema,
    background_tasks: BackgroundTasks,
    producer=Depends(get_producer),
):
    try:
        task: TaskSchema = await TaskService().create(schema)
        delivery_future = await producer.produce(
            settings.topic, value=json.dumps(task.model_dump(mode="json"))
        )
        background_tasks.add_task(delivery_future, ())
        await producer.flush()

        return task.id
    except DBException as err:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(err)
        )


@router.get(
    "/",
    response_model=list[TaskSchema],
    status_code=status.HTTP_200_OK,
    response_description="Список задач",
    response_model_exclude_none=True,
)
async def get_lits():
    return await TaskService().get_list()
