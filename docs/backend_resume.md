# Backend project resume point

Project: Fulton County Business Growth dashboard
Repository: https://github.com/aijahw-heart/Capstone-Project_Fulton_County_Business_Growth
Backend owner: project user; frontend dashboard belongs to partner.

## Current progress

- The shared Git branch is `main`; the local checkout has backend and data-cleaning edits to save.
- FastAPI CRUD routes and Google Cloud Storage upload and signed-download routes are in `src/backend/main.py` and `src/backend/gcloud_storage.py`.
- SQLite model and seeding code are in `src/backend/database.py` and `src/backend/seed_db.py`.
- The Cloud Storage bucket `fulton-growth-backup-reeve-2026` was created in project `ccis-301-capstone-project`.
- Service account `capstone-backend` was created. The user's Google account has Service Account Token Creator access. Confirm the service account itself has Storage Object User on the bucket.
- Google Cloud CLI authentication with service-account impersonation succeeded in its separate command window. VS Code PowerShell still reported that `gcloud` was not recognized; restart VS Code and check `gcloud --version` before continuing.
- The Cloud Storage upload and signed-download flows have not yet been tested successfully. Do not describe them as finished until both pass.
- The frontend currently has a FastAPI fetch helper, but still needs its data-loading line switched from the CSV to `fetch_api_data()` and its tests updated to mock the API request.
- `requirements.txt` now includes `python-multipart`, `pytest-cov`, and `flake8` for upload support and the existing CI workflow.

## Resume sequence

1. Restart VS Code; verify `gcloud --version` and project `ccis-301-capstone-project`.
2. In the VS Code PowerShell terminal, set `$env:GCS_BUCKET = "fulton-growth-backup-reeve-2026"`.
3. Confirm the bucket grants `Storage Object User` to `capstone-backend` and public access prevention remains enabled.
4. Install `requirements.txt`, run the data cleaner and SQLite seeder, then start FastAPI.
5. Use `/docs` to test `GET /data`, `POST /upload`, and the signed-download route. Keep any returned signed URL private.
6. Connect Streamlit to `fetch_api_data()`, update frontend mocks, and add/run backend CRUD tests.
7. Run pytest with coverage and Flake8; resolve failures before calling CI complete.
8. Review Git status and diffs, exclude credentials, virtual environments, and the local database, then commit and push to `main`.

## Important files

- `src/backend/main.py`: FastAPI routes and request validation.
- `src/backend/database.py`: SQLite model, indexes, and database sessions.
- `src/backend/seed_db.py`: loads the cleaned CSV into SQLite.
- `src/backend/gcloud_storage.py`: Cloud Storage upload and signed-download helpers.
- `src/frontend/app.py`: partner's Streamlit dashboard; preserve its existing charts, filters, tabs, and export.
- `.github/workflows/ci.yml`: existing test and lint workflow.

Never commit Google credentials, signed URLs, virtual environments, or local `.db` files.
