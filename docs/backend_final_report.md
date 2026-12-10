# Backend Finalization Report

**Repository:** Capstone Project – Fulton County Business Growth  
**GitHub Link:** https://github.com/aijahw-heart/Capstone-Project_Fulton_County_Business_Growth  
**Backend Framework:** FastAPI  
**Database & ORM:** SQLite & SQLAlchemy  
**Validation & Data:** Pydantic & Pandas  
**Cloud Storage:** Google Cloud Storage (GCS)  

---

## Introduction
This project shows how small business loans shaped new business growth across Fulton County from 2020 to 2022. I led the backend engineering by building the REST API, database layer, cloud storage routes, and automated test suite. My goal was to give the dashboard a fast, reliable, and well-tested source of economic data.

## Project Overview & Architecture
The backend organizes cleaned census tract data inside an SQLite database and delivers it through clean API routes to the Streamlit dashboard. It also connects directly to Google Cloud Storage so datasets and backups can be uploaded and accessed safely through signed download links.

text
[Cleaned CSV Data]
       |
       v  (seed_db.py + Pandas)
[SQLite Database: fulton_business.db] <---> [SQLAlchemy ORM: database.py]
       |
       v  (Pydantic Validation: EconomyCreate / EconomyUpdate)
[FastAPI Backend: main.py] ---> (/data, /data/{year}, /tract/{id}, /records)
       |                                |
       v                                v
[Google Cloud Storage]         [Streamlit Frontend]
(/upload & /storage/download)   (Interactive Charts & Filters)


## Backend Features
I Built the FastAPI application (src/backend/main.py) with full CRUD routes (/records) alongside filtered endpoints (/data, /data/{year}, and /tract/{tract_id}).

Designed the SQLite database model and session handlers (src/backend/database.py) to store tract IDs, counties, states, years, loan growth, and business growth.

Created Pydantic schemas (EconomyCreate and EconomyUpdate) to check incoming requests and keep years strictly between 2020 and 2022.

Built a seeding script (src/backend/seed_db.py) with Pandas to load all 977 cleaned Fulton County records from CSV into SQLite.

Connected Google Cloud Storage (src/backend/gcloud_storage.py) with /upload and /storage/download routes for cloud backups and signed download links.

# Method, Logic & Key Code Snippets
The seeding script reads the cleaned CSV file, clears older records to prevent duplicates, and loads fresh rows into SQLite in a single step. Every API request passes through Pydantic first so invalid years or missing fields get caught immediately before reaching the database.

# Final Integration and Testing Results
When I run the test, it Loaded 977 clean records across 326 Fulton County census tracts into fulton_business.db and connected them live to the frontend dashboard.

It wrote automated tests in tests/test_backend.py using FastAPI's TestClient and an isolated test database so production records remain untouched.

Verified full CRUD actions, year and tract filters, 422 validation errors, and mocked Google Cloud Storage upload and download routes.

All 17 team tests passed with 88% overall project coverage, and all backend files passed Flake8 style checks in GitHub Actions.

# Challenges and Solutions
Git Workflow and Merge Conflicts: My partner and I ran into push, pull, and merge conflicts because we were pushing updates without pulling first and accidentally tracked local folders like .idea and .venv]. We solved this by syncing with git pull before every session, resolving conflicts together, and tightening .gitignore.

Preserving Leading Zeros in Tract IDs: Reading census tract IDs as plain numbers stripped leading zeros and broke lookups. I fixed this by reading tract_id as a string in Pandas and defining it as text across SQLAlchemy and Pydantic.

Testing Cloud Routes Offline: Running automated tests against live Google Cloud Storage required credentials that CI pipelines do not store. I used monkeypatch in pytest to mock the upload and signed URL helpers so cloud routes could be tested safely offline.

# Shared Team Contributions
I built the FastAPI backend, database seeding pipeline, Google Cloud Storage integration, and backend tests, while my partner built the Streamlit dashboard, Plotly charts, and presentation slides. Together, we connected the frontend to the /data endpoint, aligned package versions in requirements.txt, and fixed Flake8 issues to keep our CI pipeline green.

# Personal Reflection
Building this backend strengthened my skills in API design, input validation, cloud storage integration, and automated testing. It also showed me how essential disciplined Git habits are when two developers work on the same codebase every day. In future projects, I will configure .gitignore from day one and work on separate feature branches before merging into main.

# Future Improvements
Add query parameters directly to /data so filtering runs inside SQLite instead of loading all 977 records first.

Add API key or token authentication to protect the POST, PUT, DELETE, and /upload routes.

# Conclusion
The backend API, database layer, and cloud storage integration is now  working well with the frontend dashboard. Together, our full stack app turns raw Fulton County loan and business data into clear, validated insights that anyone can explore interactively.


