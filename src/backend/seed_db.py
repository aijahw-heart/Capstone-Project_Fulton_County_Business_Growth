import csv
from database import SessionLocal, Economy, init_db


def seed_database():
    init_db()
    db = SessionLocal()

    with open("data/cleaned_fulton_county.csv", mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            record = Economy(
                tract_id=row["tract_id"],
                county=row["county"],
                state=row["state"],
                year=int(row["year"]),
                loans_growth=float(row["loans_growth"]),
                business_growth=float(row["business_growth"])
            )
            db.add(record)


    db.commit()
    db.close()
    print("Database seeded successfully!")


if __name__ == "__main__":
    seed_database()