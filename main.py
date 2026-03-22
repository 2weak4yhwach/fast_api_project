from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel
import controller

app = FastAPI(title="Distributed Database REST API")


@app.on_event("startup")
def startup_event():
    controller.run_startup_checks()


class Record(BaseModel):
    id: int
    name: str
    data: str
    target_db: str


@app.post("/create/")
def create_record(record: Record):
    return controller.route_create(record)

@app.get("/read/{target_db}/{item_id}")
def read_record(target_db: str, item_id: int):
    return controller.route_read(target_db, item_id)

@app.put("/update/")
def update_record(record: Record):
    return controller.route_update(record)

@app.delete("/delete/{target_db}/{item_id}")
def delete_record(target_db: str, item_id: int):
    return controller.route_delete(target_db, item_id)