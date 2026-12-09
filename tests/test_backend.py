from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from src.backend.database import Base, get_db
from src.backend.main import app

engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
Testing = sessionmaker(bind=engine)
Base.metadata.create_all(engine)


def override_db():
    with Testing() as db:
        yield db


app.dependency_overrides[get_db] = override_db
client = TestClient(app)


def test_record_crud():
    body = {
        "tract_id": "13121000100", "county": "Fulton County",
        "state": "Georgia", "year": 2020,
        "loans_growth": 10, "business_growth": 20,
    }
    saved = client.post("/records", json=body)
    assert saved.status_code == 200
    record_id = saved.json()["id"]
    assert client.get(f"/records/{record_id}").status_code == 200
    changed = client.put(
        f"/records/{record_id}", json={"year": 2021}
    )
    assert changed.json()["year"] == 2021
    assert client.delete(f"/records/{record_id}").status_code == 200
    assert client.get(f"/records/{record_id}").status_code == 404


def test_api_reads_and_validates_records():
    body = {
        "tract_id": "13121000300", "county": "Fulton County",
        "state": "Georgia", "year": 2022,
        "loans_growth": 12, "business_growth": 8,
    }
    created = client.post("/records", json=body)
    assert created.status_code == 200
    record = created.json()
    assert client.get("/data/2022").json()[0]["id"] == record["id"]
    tract = client.get("/tract/13121000300").json()
    assert tract[0]["year"] == 2022
    invalid = client.post("/records", json={**body, "year": 2019})
    assert invalid.status_code == 422


def test_cloud_storage_routes(monkeypatch):
    monkeypatch.setenv("GCS_BUCKET", "test-bucket")
    monkeypatch.setattr(
        "src.backend.main.upload_file",
        lambda bucket, name, file_obj: name,
    )
    upload = client.post(
        "/upload",
        files={"file": ("..\\growth.csv", b"year,value\n2020,1")},
    )
    assert upload.json() == {"file": "backups/growth.csv"}

    monkeypatch.setattr(
        "src.backend.main.signed_download_url",
        lambda bucket, name: "https://example.test/signed",
    )
    download = client.get("/storage/download/backups/growth.csv")
    assert download.json()["url"] == "https://example.test/signed"
    assert client.get("/storage/download/private.csv").status_code == 404
