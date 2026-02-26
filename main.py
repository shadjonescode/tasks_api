from fastapi import FastAPI
from pydantic import BaseModel
from sqlmodel import SQLModel, Field, create_engine, Session, select

app = FastAPI()

sqlite_file_name = "database.db"
engine = create_engine(f"sqlite:///{sqlite_file_name}", echo=True)

class Task(SQLModel, table = True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    done: bool = False

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/echo")
def echo(data: dict):
    return {"you_sent": data}

@app.post("/task")
def create_task(task: Task):
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get("/tasks")
def get_tasks():
    with Session(engine) as session:
        return session.exec(select(Task)).all()