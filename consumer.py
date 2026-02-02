import time
import asyncio
import json
import asyncpg
from asyncpg.pool import Pool
from confluent_kafka import Consumer
from src.settings import settings

import logging

logger = logging.getLogger()


async def work(msg: str, pool: Pool):
    async with pool.acquire() as conn:
        try:
            if task := json.loads(msg):
                await conn.execute(
                    "UPDATE tasks SET status='processing', updated_at=CURRENT_TIMESTAMP WHERE id=$1",
                    task.get("id"),
                )
                time.sleep(5)
                await conn.execute(
                    "UPDATE tasks SET status='done', result='succesfuly', updated_at=CURRENT_TIMESTAMP WHERE id=$1",
                    task.get("id"),
                )
        except (TypeError, json.JSONDecodeError) as err:
            logger.error(err)


async def main():
    c = Consumer(
        {
            "bootstrap.servers": settings.broker_url,
            "group.id": "test-group",
            "auto.offset.reset": "earliest",
        }
    )

    c.subscribe([settings.topic])

    async with asyncpg.create_pool(
        settings.consumer_db_url,
        min_size=10,
        max_size=500,
        max_inactive_connection_lifetime=300,
    ) as pool:
        if pool.is_closing():
            raise Exception("Db not connected")

        while True:
            msg = c.poll(1.0)

            if msg is None:
                continue

            if msg.error():
                print("Consumer error: {}".format(msg.error()))
                continue
            await work(msg.value().decode("utf-8"), pool)
            print("Received message: {}".format(msg.value().decode("utf-8")))

    c.close()


if __name__ == "__main__":
    logger.info("Start consumer succesfuly")
    asyncio.run(main())
