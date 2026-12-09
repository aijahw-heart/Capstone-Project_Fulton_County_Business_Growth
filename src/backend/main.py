import os
from pathlib import Path
from typing import Optional

from fastapi import (
    FastAPI, Depends, File, HTTPException, UploadFile
)
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from src.backend.database import Economy, get_db, init_db
from src.backend.gcloud_storage import signed_download_url, upload_file

app = FastAPI(title="Fulton County Business Growth API")
init_db()


class EconomyCreate(BaseModel):
    tract_id: str = Field(min_length=1)
    county: str = Field(min_length=1)
    state: str = Field(min_length=1)
    year: int = Field(ge=2020, le=2022)
    loans_growth: float
    business_growth: float


class EconomyUpdate(BaseModel):
    tract_id: Optional[str] = None
    county: Optional[str] = None
    state: Optional[str] = None
    year: Optional[int] = Field(default=None, ge=2020, le=2022)
    loans_growth: Optional[float] = None
    business_growth: Optional[float] = None


FIELDS = (
    "id", "tract_id", "county", "state", "year",
    "loans_growth", "business_growth"
)


def as_dict(row):
    return {name: getattr(row, name) for name in FIELDS}


def find_record(db, record_id):
    row = db.query(Economy).filter(Economy.id == record_id).first()
    if row is None:
        raise HTTPException(404, "Record not found")
    return row


@app.get("/")
def home():
    return {"message": "Welcome to the Fulton County Business Growth API!"}


@app.get("/data")
def all_data(db: Session = Depends(get_db)):
    return [as_dict(row) for row in db.query(Economy).all()]


@app.get("/data/{year}")
def data_by_year(year: int, db: Session = Depends(get_db)):
    rows = db.query(Economy).filter(Economy.year == year).all()
    return [as_dict(row) for row in rows]


@app.get("/tract/{tract_id}")
def data_by_tract(tract_id: str, db: Session = Depends(get_db)):
    rows = db.query(Economy).filter(Economy.tract_id == tract_id).all()
    if not rows:
        raise HTTPException(404, "Census tract not found")
    return [as_dict(row) for row in rows]


@app.get("/records/{record_id}")
def read_record(record_id: int, db: Session = Depends(get_db)):
    return as_dict(find_record(db, record_id))


@app.post("/records")
def create_record(data: EconomyCreate, db: Session = Depends(get_db)):
    row = Economy(**data.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return as_dict(row)


@app.put("/records/{record_id}")
def update_record(record_id: int, data: EconomyUpdate,
                  db: Session = Depends(get_db)):
    row = find_record(db, record_id)
    for name, value in data.model_dump(exclude_unset=True).items():
        setattr(row, name, value)
    db.commit()
    db.refresh(row)
    return as_dict(row)


@app.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    db.delete(find_record(db, record_id))
    db.commit()
    return {"message": "Record deleted"}


def bucket_name():
    name = os.getenv("GCS_BUCKET")
    if not name:
        raise HTTPException(503, "Set GCS_BUCKET first")
    return name


@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    filename = (file.filename or "data.csv").replace("\\", "/")
    filename = filename.rsplit("/", 1)[-1]
    if not filename.lower().endswith(".csv"):
        raise HTTPException(400, "Upload a CSV file")
    object_name = f"backups/{Path(filename).name}"
    try:
        saved = upload_file(bucket_name(), object_name, file.file)
    except Exception as error:
        raise HTTPException(503, "Cloud upload failed") from error
    return {"file": saved}


@app.get("/storage/download/{object_name:path}")
def download_csv(object_name: str):
    if not object_name.startswith("backups/"):
        raise HTTPException(404, "File not found")
    try:
        url = signed_download_url(bucket_name(), object_name)
    except Exception as error:
        raise HTTPException(503, "Cloud download failed") from error
    if url is None:
        raise HTTPException(404, "File not found")
    return {"url": url}
