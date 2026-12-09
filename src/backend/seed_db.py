from pathlib import Path

import pandas as pd

from src.backend.database import Economy, SessionLocal, init_db


def seed_database():
    init_db()
    csv_file = (
        Path(__file__).resolve().parents[2]
        / "data" / "cleaned_fulton_county.csv"
    )
    data = pd.read_csv(csv_file, dtype={"tract_id": str})
    rows = [
        Economy(
            tract_id=row["tract_id"], county=row["county"],
            state=row["state"], year=int(row["year"]),
            loans_growth=float(row["loans_growth"]),
            business_growth=float(row["business_growth"])
        )
        for row in data.to_dict("records")
    ]
    with SessionLocal() as db:
        db.query(Economy).delete()
        db.add_all(rows)
        db.commit()
    print(f"Loaded {len(rows)} records into SQLite.")


if __name__ == "__main__":
    seed_database()
