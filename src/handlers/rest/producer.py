from confluent_kafka.aio import AIOProducer
from src.settings import settings


async def get_producer():
    producer = AIOProducer(
        {
            "bootstrap.servers": settings.broker_url,
            "client.id": "python-producer-advanced",
            "batch.size": 32768,
            "linger.ms": 5,
            "acks": "all",
            "retries": 3,
            "retry.backoff.ms": 100,
            "max.in.flight.requests.per.connection": 5,
        }
    )

    return producer
