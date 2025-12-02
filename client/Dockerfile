FROM python:3.10-slim

WORKDIR /app
COPY ./client/src /app

RUN pip install flask

EXPOSE 5002

CMD ["python", "app.py"]
