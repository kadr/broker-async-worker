import logging
from typing import Literal

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from src.handlers.rest.task import router as task_router
from src.handlers.rest.producer import get_producer

level: int = logging.DEBUG
logging.basicConfig(level=level)

trash_loggers = ["httpcore", "httpx", "aio_pika", "aiormq", "kafka-ui"]
for logger_name in trash_loggers:
    logging.getLogger(logger_name).setLevel(logging.WARNING)
VERSION = "0.1"
PREFIX: str = "/api/v1"

logger = logging.getLogger()

app_cfg = {"version": VERSION}
app = FastAPI(title="Async service with Brocker", **app_cfg)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

OkAnswer = Literal["OK"]


@app.get("/liveness", include_in_schema=False)
async def liveness() -> OkAnswer:
    return "OK"


app.include_router(task_router, prefix=PREFIX, dependencies=[Depends(get_producer)])
