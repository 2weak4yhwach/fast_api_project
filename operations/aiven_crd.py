import os
from sqlalchemy import create_engine, text


raw_url = os.getenv("AIVEN_URL")


if raw_url and "?" in raw_url:
    clean_url = raw_url.split("?")[0]
else:
    clean_url = raw_url

engine = create_engine(clean_url, connect_args={"ssl": {}})

def create(record):
    with engine.connect() as conn:
        conn.execute(text("INSERT INTO records (id, name, data) VALUES (:id, :name, :data)"), {"id": record.id, "name": record.name, "data": record.data})
        conn.commit()
    return {"status": "success", "db": "aiven", "operation": "create"}

def read(item_id):
    with engine.connect() as conn:
        res = conn.execute(text("SELECT * FROM records WHERE id=:id"), {"id": item_id}).fetchone()
    return res._asdict() if res else {}

def update(record):
    with engine.connect() as conn:
        conn.execute(text("UPDATE records SET name=:name, data=:data WHERE id=:id"), {"id": record.id, "name": record.name, "data": record.data})
        conn.commit()
    return {"status": "success", "db": "aiven", "operation": "update"}

def delete(item_id):
    with engine.connect() as conn:
        conn.execute(text("DELETE FROM records WHERE id=:id"), {"id": item_id})
        conn.commit()
    return {"status": "success", "db": "aiven", "operation": "delete"}