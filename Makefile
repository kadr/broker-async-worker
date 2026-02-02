export DB_URL=postgresql+asyncpg://test:weiorfhsdjkfhkjsdhklsd@postgres/tasks_db
export CONSUMER_DB_URL=postgresql://test:weiorfhsdjkfhkjsdhklsd@postgres/tasks_db
export BROKER_URL=kafka:9092
export TOPIC=test-topic
up:
	sudo chmod -R 777 data  && docker compose up --remove-orphans -d && docker compose logs -f --tail=300

down:
	docker compose down

ps:
	docker compose ps

exec:
	docker compose exec "$(CON)" bash

logs:
	docker compose logs -f --tail=300 $(CON)

build:
	sudo chmod -R 777 data && docker compose up --build --remove-orphans -d && docker compose logs -f --tail=300

restart:
	sudo chmod -R 777 data && docker compose down && docker compose up --remove-orphans -d && docker compose logs -f --tail=300

