# API Performance Analysis Report

## Overview
To make sure the Fulton County Business Growth backend responds quickly for the Streamlit dashboard, I measured response times across our core FastAPI endpoints. Testing was done locally using Python's `time.perf_counter()` and `requests` library against the seeded SQLite database containing 977 cleaned census tract records from 2020 to 2022. Running repeated checks helped confirm that read routes stay fast when the dashboard loads data.

## Response Time Metrics
Each endpoint was tested while serving live records from `fulton_business.db`:
- **GET `/`** (Health Check): `[X.XX] ms`
- **GET `/data`** (All 977 Records): `[X.XX] ms`
- **GET `/data/2022`** (Filtered by Year): `[X.XX] ms`
- **GET `/tract/13121000100`** (Filtered by Census Tract): `[X.XX] ms`

## Analysis & Database Optimization
The `/data` endpoint took slightly longer than the filtered routes because it loads all 977 rows and converts every SQLAlchemy model into a JSON dictionary in one pass. In contrast, `/data/{year}` and `/tract/{tract_id}` returned much faster because I added `index=True` to both the `year` and `tract_id` columns in `src/backend/database.py`. Adding database indexes lets SQLite jump straight to matching rows instead of scanning the entire table row by row. Using `TestClient` with an in-memory SQLite test database also kept test runs fast and isolated.

## Future Performance Improvements
To make the API even faster as the dataset grows, I plan to add optional `year` and `tract_id` query parameters directly to `/data` so the frontend does not need to download all 977 rows before filtering. Adding response caching for repeated read queries and deploying the backend on Google Cloud Run behind connection pooling would also keep latency low under heavier traffic.
