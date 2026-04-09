import time
time.sleep(15)

from fastapi import FastAPI, HTTPException
from database import SessionLocal, engine, Base
from models.customer import Customer
from services.ingestion import fetch_all_data

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.post("/api/ingest")
def ingest():
    db = SessionLocal()

    data = fetch_all_data()
    count = 0

    for item in data:
        existing = db.query(Customer).filter_by(
            customer_id=item["customer_id"]
        ).first()

        if existing:
            for key, value in item.items():
                setattr(existing, key, value)
        else:
            db.add(Customer(**item))

        count += 1

    db.commit()
    db.close()

    return {"status": "success", "records_processed": count}


@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()

    offset = (page - 1) * limit
    data = db.query(Customer).offset(offset).limit(limit).all()

    db.close()
    return data


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()

    customer = db.query(Customer).filter_by(
        customer_id=customer_id
    ).first()

    db.close()

    if not customer:
        raise HTTPException(status_code=404, detail="Not found")

    return customer