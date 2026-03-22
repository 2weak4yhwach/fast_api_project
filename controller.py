from fastapi import HTTPException
from sqlalchemy import text
from operations import neon_crd, aiven_crd, mongo_crd, redis_crd, aws_crd

def run_startup_checks():
    print("--- System Startup: Database Health Check ---")
 
    try:
        with neon_crd.engine.connect() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS records (
                    id INT PRIMARY KEY,
                    name VARCHAR(50) NOT NULL,
                    data TEXT NOT NULL
                );
            """))
            conn.commit()
        print("Neon (Postgres): OK - Table Ready")
    except Exception as e:
        print(f"Neon (Postgres): FAILED - {e}")


    try:
        with aiven_crd.engine.connect() as conn:
            conn.execute(text("""
                CREATE TABLE IF NOT EXISTS records (
                    id INT PRIMARY KEY,
                    name VARCHAR(50) NOT NULL,
                    data TEXT NOT NULL
                );
            """))
            conn.commit()
        print("Aiven (MySQL): OK - Table Ready")
    except Exception as e:
        print(f"Aiven (MySQL): FAILED - {e}")


    try:
        mongo_crd.client.admin.command('ping')
        print("MongoDB: OK")
    except Exception as e:
        print(f"MongoDB: FAILED - {e}")

   
    try:
        if redis_crd.client.ping():
            print("Redis: OK")
    except Exception as e:
        print(f"Redis: FAILED - {e}")

 
    try:
        aws_crd.table.table_status
        print("DynamoDB: OK")
    except Exception as e:
        print(f"DynamoDB: FAILED - Ensure 'Records' table is created in AWS - {e}")
        
    print("-------------------------------------------")




def route_create(record):
    # GLOBAL BROADCAST: Save to ALL databases
    if record.target_db.lower() == "all":
        return {
            "status": "global_success",
            "operation": "create",
            "details": {
                "neon": neon_crd.create(record),
                "aiven": aiven_crd.create(record),
                "mongo": mongo_crd.create(record),
                "redis": redis_crd.create(record),
                "aws": aws_crd.create(record)
            }
        }


    if record.target_db == "neon": return neon_crd.create(record)
    if record.target_db == "aiven": return aiven_crd.create(record)
    if record.target_db == "mongo": return mongo_crd.create(record)
    if record.target_db == "redis": return redis_crd.create(record)
    if record.target_db == "aws": return aws_crd.create(record)
    raise HTTPException(status_code=400, detail="Invalid target_db")

def route_read(target_db, item_id):
    # GLOBAL READ: Fetch from ALL databases to compare
    if target_db.lower() == "all":
        return {
            "status": "global_success",
            "operation": "read",
            "details": {
                "neon": neon_crd.read(item_id),
                "aiven": aiven_crd.read(item_id),
                "mongo": mongo_crd.read(item_id),
                "redis": redis_crd.read(item_id),
                "aws": aws_crd.read(item_id)
            }
        }

    if target_db == "neon": return neon_crd.read(item_id)
    if target_db == "aiven": return aiven_crd.read(item_id)
    if target_db == "mongo": return mongo_crd.read(item_id)
    if target_db == "redis": return redis_crd.read(item_id)
    if target_db == "aws": return aws_crd.read(item_id)
    raise HTTPException(status_code=400, detail="Invalid target_db")

def route_update(record):
 
    if record.target_db.lower() == "all":
        return {
            "status": "global_success",
            "operation": "update",
            "details": {
                "neon": neon_crd.update(record),
                "aiven": aiven_crd.update(record),
                "mongo": mongo_crd.update(record),
                "redis": redis_crd.update(record),
                "aws": aws_crd.update(record)
            }
        }

    if record.target_db == "neon": return neon_crd.update(record)
    if record.target_db == "aiven": return aiven_crd.update(record)
    if record.target_db == "mongo": return mongo_crd.update(record)
    if record.target_db == "redis": return redis_crd.update(record)
    if record.target_db == "aws": return aws_crd.update(record)
    raise HTTPException(status_code=400, detail="Invalid target_db")

def route_delete(target_db, item_id):
 
    if target_db.lower() == "all":
        return {
            "status": "global_success",
            "operation": "delete",
            "details": {
                "neon": neon_crd.delete(item_id),
                "aiven": aiven_crd.delete(item_id),
                "mongo": mongo_crd.delete(item_id),
                "redis": redis_crd.delete(item_id),
                "aws": aws_crd.delete(item_id)
            }
        }

    if target_db == "neon": return neon_crd.delete(item_id)
    if target_db == "aiven": return aiven_crd.delete(item_id)
    if target_db == "mongo": return mongo_crd.delete(item_id)
    if target_db == "redis": return redis_crd.delete(item_id)
    if target_db == "aws": return aws_crd.delete(item_id)
    raise HTTPException(status_code=400, detail="Invalid target_db")