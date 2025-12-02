from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import os

app = FastAPI()

DB_PATH = "../../db/events.db"

class Event(BaseModel):
    title: str
    start_date: str
    end_date: str
    location: str
    note: str

def init_db():
    os.makedirs("../../db", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL,
            location TEXT NOT NULL,
            note TEXT NOT NULL
        );
    """)
    conn.commit()
    conn.close()

@app.on_event("startup")
def startup_event():
    init_db()

@app.post("/add_event")
def add_event(event: Event):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO events (title, start_date, end_date, location, note) VALUES (?, ?, ?, ?, ?)",
        (event.title, event.start_date, event.end_date, event.location, event.note)
    )
    conn.commit()
    conn.close()
    return {"status": "ok", "message": "Event added"}

@app.get("/events")
def get_events():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    rows = cursor.execute(
        "SELECT id, title, start_date, end_date, location, note FROM events"
    ).fetchall()
    conn.close()
    return [
        {
            "id": row[0],
            "title": row[1],
            "start_date": row[2],
            "end_date": row[3],
            "location": row[4],
            "note": row[5]
        } for row in rows
    ]
