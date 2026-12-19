FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential pkg-config default-libmysqlclient-dev
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN python manage.py collectstatic --noinput
CMD ["sh","-c","python manage.py migrate --noinput && gunicorn minimarket.wsgi -b 0.0.0.0:8000"]
