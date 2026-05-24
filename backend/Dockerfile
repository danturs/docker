FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir fastapi==0.95.2 starlette==0.27.0 jinja2==3.1.2 sqlalchemy psycopg2-binary uvicorn python-multipart

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
