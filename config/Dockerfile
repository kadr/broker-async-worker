
FROM python:3.13-slim
RUN useradd -m -u 1000 appuser
WORKDIR /producer-app
COPY /requirements /requirements
ENV TZ=Etc/UTC
RUN apt-get update && apt-get install -y tzdata && \
  apt-get clean && \
  pip install virtualenv && \
  virtualenv -p python venv && \
  /bin/bash -c "source venv/bin/activate" && \
  pip install --upgrade setuptools && pip install -r /requirements/base.txt
COPY --chown=appuser:appuser . .
USER appuser
ENTRYPOINT ["/app/config/docker-entrypoint.sh"]
