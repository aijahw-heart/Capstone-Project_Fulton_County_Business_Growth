# Backend integration resume point

Repository: https://github.com/aijahw-heart/Capstone-Project_Fulton_County_Business_Growth
Cloud project: `ccis-301-capstone-project`
Bucket: `fulton-growth-backup-reeve-2026`
Service account: `capstone-backend@ccis-301-capstone-project.iam.gserviceaccount.com`

## Verified locally

- FastAPI CRUD, year and tract reads, validation, and mocked Cloud Storage routes
  are covered by `tests/test_backend.py`.
- Streamlit reads `/data` from FastAPI; its tests mock the API response.
- Local API and dashboard smoke check passed with 977 API records.
- Cleaned CSV and SQLite both contain 977 records (2020–2022); 326 tracts,
  325 with all three years; no nulls or duplicate CSV rows.
- `python -m pytest -q -p no:cacheprovider`: 17 passed.
- `python -m flake8 src tests data`: passed.
- PyArrow is pinned to 15.0.2 to match NumPy 1.26.4 and prevent the Streamlit
  table-rendering import error.

## Still verify before calling cloud storage finished

1. In Google Cloud Console, confirm the service account has the
   `Storage Object User` role on the private bucket.
2. In the VS Code terminal, set `$env:GCS_BUCKET = "fulton-growth-backup-reeve-2026"`.
3. With local ADC impersonation active, use FastAPI `/docs` to upload a CSV,
   then request its signed download. The URL is temporary; do not share it.
4. Never commit ADC credentials, signed URLs, virtual environments, or the
   generated SQLite database.

## Run locally

Terminal 1: `python -m uvicorn src.backend.main:app --reload`

Terminal 2: `python -m streamlit run src/frontend/app.py`

Open API docs at `http://127.0.0.1:8000/docs` and dashboard at
`http://localhost:8501`.

The partner's existing dashboard layout, plots, filters, tabs, and CSV export
were preserved. `src/backend/backend.py` is currently empty and unused; leave
it untouched unless the team confirms it can be removed.
