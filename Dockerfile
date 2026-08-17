FROM python:3.10-slim

# system deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# create non-root user
ENV APP_USER=appuser
RUN useradd -m -d /home/${APP_USER} -s /bin/bash ${APP_USER}

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app

RUN chown -R ${APP_USER}:${APP_USER} /app
USER ${APP_USER}

ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

EXPOSE 8000

CMD [ "gunicorn", "--workers", "3", "--bind", "0.0.0.0:8000", "wsgi:app" ]
