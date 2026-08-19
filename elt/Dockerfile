FROM python:3.8-slim

WORKDIR /usr/src/app

RUN apt-get update && apt-get install -y wget gnupg \
    && wget --quiet -O - https://www.postgresql.org/media/keys/ACCC4CF8.asc | apt-key add - \
    && echo "deb http://apt.postgresql.org/pub/repos/apt/ bookworm-pgdg main" > /etc/apt/sources.list.d/pgdg.list \
    && apt-get update \
    && apt-get install -y postgresql-client-18

COPY elt_script.py .

CMD ["python", "elt_script.py"]
