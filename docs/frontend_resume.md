# Frontend Integration Resume Point

Repository: [Capstone Project – Fulton County Business Growth](https://github.com/aijahw-heart/Capstone-Project_Fulton_County_Business_Growth)

Frontend Framework: Streamlit  
Visualization Library: Plotly  
Data Analysis: Pandas  
Backend Connection: FastAPI `/data` endpoint

## Completed Frontend Features

- Developed an interactive Streamlit dashboard to analyze small business loans and new business growth in Fulton County from 2020–2022.
- Connected the frontend to FastAPI to retrieve data from the SQLite database.
- Implemented census tract and year filters.
- Displayed summary statistics, including total records, average loan growth, average business growth, and correlation.
- Created interactive bar charts, line graphs, and scatter plots.
- Organized the dashboard into three tabs: Economic Analysis, Census Tract Data, and Ethics Analysis.
- Added a CSV download button for filtered records.
- Implemented a complete census tract filter to improve consistency across all three research years.
- Displayed missing values, duplicate records, and census tract representation for ethical data analysis.

## Verified Locally

- Streamlit successfully retrieves 977 records from the FastAPI backend.
- The dataset contains 326 census tracts, including 325 with all three years.
- Frontend tests mock the API response instead of reading directly from the CSV.
- Frontend testing covers dashboard rendering, data loading, calculations, filters, correlation, empty datasets, and large datasets.
- All 14 frontend tests passed in the previous frontend test run.
- The latest team test run reported 17 passing tests.
- Flake8 passed for the source code, tests, and data scripts.
- PyArrow was pinned to version 15.0.2 for compatibility with NumPy 1.26.4.

## Still Verify Before Final Submission

1. Confirm that the dashboard works with the latest backend updates.
2. Verify that all charts, filters, tabs, and CSV downloads work correctly.
3. Run the frontend tests and generate an updated XML test report.
4. Verify code coverage and GitHub Actions results.
5. Update the README, presentation, and dashboard screenshots.
6. Confirm deployment status before describing the application as deployed.

## Run Locally

Terminal 1 – Backend:

`python -m uvicorn src.backend.main:app --reload`

Terminal 2 – Frontend:

`python -m streamlit run src/frontend/app.py`

Dashboard: http://localhost:8501

API Documentation: http://127.0.0.1:8000/docs

## Frontend Testing

Run frontend tests:

`python -m pytest tests/test_frontend.py -v`

Generate frontend coverage and XML report:

`python -m pytest tests/test_frontend.py --cov=src/frontend --cov-report=term-missing --junitxml=pytest_frontend_report.xml`

Check frontend code quality:

`python -m flake8 src/frontend tests/test_frontend.py`

## Important Notes

The existing dashboard layout, visualizations, filters, tabs, ethics analysis, and CSV export were preserved during backend integration.

The frontend now retrieves records through FastAPI instead of directly reading the cleaned CSV. The backend must be running for the dashboard to retrieve live data.

Do not commit virtual environments, credentials, generated SQLite databases, or sensitive configuration files.