FROM python:3.10-slim

WORKDIR /app

# server/src 폴더 전체를 복사
COPY server/src /app

RUN pip install fastapi uvicorn pydantic

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
