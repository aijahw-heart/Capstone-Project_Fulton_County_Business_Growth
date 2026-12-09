from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal, Economy

app = FastAPI(title="Fulton County Business Growth API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Fulton County Business Growth API!"}

@app.get("/data", response_model=List[dict])
def get_all_data(db: Session = Depends(get_db)):
    records = db.query(Economy).all()
    return [
        {
            "id": r.id,
            "tract_id": r.tract_id,
            "county": r.county,
            "state": r.state,
            "year": r.year,
            "loans_growth": r.loans_growth,
            "business_growth": r.business_growth
        } for r in records
    ]

@app.get("/data/{year}", response_model=List[dict])
def get_data_by_year(year: int, db: Session = Depends(get_db)):
    records = db.query(Economy).filter(Economy.year == year).all()
    return [
        {
            "id": r.id,
            "tract_id": r.tract_id,
            "county": r.county,
            "state": r.state,
            "year": r.year,
            "loans_growth": r.loans_growth,
            "business_growth": r.business_growth
        } for r in records
    ]

@app.get("/tract/{tract_id}", response_model=List[dict])
def get_data_by_tract(tract_id: str, db: Session = Depends(get_db)):
    records = db.query(Economy).filter(Economy.tract_id == tract_id).all()
    if not records:
        raise HTTPException(status_code=404, detail="Census tract not found")
    return [
        {
            "id": r.id,
            "tract_id": r.tract_id,
            "county": r.county,
            "state": r.state,
            "year": r.year,
            "loans_growth": r.loans_growth,
            "business_growth": r.business_growth
        } for r in records
    ]

