import os
from sqlalchemy import create_engine, text

engine = create_engine(os.getenv("NEON_URL"), pool_pre_ping=True, pool_recycle=300)

def create(record):
    with engine.connect() as conn:
        conn.execute(text("INSERT INTO records (id, name, data) VALUES (:id, :name, :data)"), {"id": record.id, "name": record.name, "data": record.data})
        conn.commit()
    return {"status": "success", "db": "neon", "operation": "create"}

def read(item_id):
    with engine.connect() as conn:
        res = conn.execute(text("SELECT * FROM records WHERE id=:id"), {"id": item_id}).fetchone()
    return res._asdict() if res else {}

def update(record):
    with engine.connect() as conn:
        conn.execute(text("UPDATE records SET name=:name, data=:data WHERE id=:id"), {"id": record.id, "name": record.name, "data": record.data})
        conn.commit()
    return {"status": "success", "db": "neon", "operation": "update"}

def delete(item_id):
    with engine.connect() as conn:
        conn.execute(text("DELETE FROM records WHERE id=:id"), {"id": item_id})
        conn.commit()
    return {"status": "success", "db": "neon", "operation": "delete"}