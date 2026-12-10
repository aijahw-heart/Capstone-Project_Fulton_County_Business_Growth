# Frontend Finalization Report

Repository: [Capstone Project – Fulton County Business Growth](https://github.com/aijahw-heart/Capstone-Project_Fulton_County_Business_Growth)

**Frontend Framework:** Streamlit  
**Visualization Library:** Plotly  
**Data Analysis:** Pandas  
**Backend Connection:** FastAPI `/data` endpoint

## Completed Frontend Features

- Developed an interactive Streamlit dashboard to analyze small business loans and new business growth in Fulton County from 2020–2022.
- Integrated the frontend with FastAPI to retrieve economic data from the SQLite database.
- Implemented census tract and year filters.
- Displayed summary statistics, including total records, average loan growth, average business growth, and correlation.
- Created interactive bar charts, line graphs, and scatter plots.
- Organized the dashboard into three tabs: Economic Analysis, Census Tract Data, and Ethics Analysis.
- Added a CSV download button for filtered records.
- Implemented a complete census tract filter to improve consistency across all three research years.
- Displayed missing values, duplicate records, and census tract representation to promote ethical data analysis.
- Added explanations of correlation, privacy, transparency, and potential data bias.

## Final Integration Results

- Streamlit successfully retrieves 977 records from the FastAPI backend.
- The dataset contains 326 census tracts, including 325 with all three research years.
- The frontend retrieves data through the API instead of directly reading the cleaned CSV.
- Dashboard statistics, visualizations, and tables update when users change their selected filters.
- The cleaned dataset contains no missing values or duplicate rows.

## Final Testing Results

- All 17 tests passed during the latest reported team test run.
- Frontend code coverage reached 95%.
- Overall project code coverage reached 88%.
- Frontend coverage exceeded the 90% target.
- Frontend tests mock API responses to evaluate dashboard functionality.
- Testing covers data loading, dashboard rendering, calculations, filters, correlation, empty datasets, and large datasets.
- Flake8 passed for the source code, tests, and data scripts in the reported team checks.
- GitHub Actions was configured to automate testing and code quality checks.
- PyArrow was pinned to version 15.0.2 for compatibility with NumPy 1.26.4.

Although the overall project coverage was slightly below the 90% target, the frontend exceeded the expected coverage goal.

## Ethical Data Practices

The dashboard uses aggregated census tract data rather than individual personal information. Missing values and duplicate records are displayed to promote transparency.

The complete census tract filter allows users to compare all available records with census tracts represented in all three research years. This improves consistency and helps evaluate the effects of incomplete representation. However, this approach does not eliminate all potential bias.

The dashboard also explains that correlation does not imply causation.

## Challenges and Solutions

- **Incomplete census tract records:** Added a complete census tract filter to improve consistency.
- **GitHub merge conflicts:** Resolved conflicts while preserving both team members' contributions.
- **Python formatting errors:** Used Autopep8 and manual corrections to address Flake8 violations.
- **CI pipeline errors:** Corrected formatting issues and pushed updated code to GitHub.
- **Dependency compatibility:** Updated dependency versions to resolve Streamlit table-rendering issues.
- **Backend integration:** Updated the frontend to retrieve records through FastAPI instead of directly reading the CSV file.

## Final Presentation Contributions

I created the PowerPoint presentation for our final capstone demonstration. The presentation included:

- Project overview and research question.
- Technical architecture and application components.
- Frontend and backend features.
- Key findings and ethical data practices.
- Individual team contributions.
- Challenges, testing results, and conclusion.

During the live demonstration, I explained the frontend dashboard, API integration, interactive visualizations, filtering options, and ethical data practices.

## Personal Reflection

Throughout this project, I improved my understanding of frontend development, API integration, automated testing, GitHub, and teamwork. I gained experience developing an interactive dashboard and presenting technical information.

One area I would like to improve is explaining my code more clearly. During the final presentation, I wish I could have provided more detailed explanations of how my functions worked and how the frontend communicated with the backend.

In future projects, I plan to spend more time reviewing my code and practicing my technical explanations before presenting.

## Future Improvements

- Implement Streamlit caching to reduce repeated API requests.
- Use backend filtering to retrieve only the requested records.
- Measure API response times under different workloads.
- Increase overall project test coverage to at least 90%.
- Improve dashboard scalability for larger datasets.
- Improve technical documentation and presentation skills.

## Run Locally

### Terminal 1 – Backend

`python -m uvicorn src.backend.main:app --reload`

### Terminal 2 – Frontend

`python -m streamlit run src/frontend/app.py`

Dashboard: [http://localhost:8501](http://localhost:8501)

API Documentation: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Testing Commands

### Run Frontend Tests

`python -m pytest tests/test_frontend.py -v`

### Generate Frontend Coverage and XML Report

`python -m pytest tests/test_frontend.py --cov=src/frontend --cov-report=term-missing --junitxml=pytest_frontend_report.xml`

### Run All Project Tests

`python -m pytest --cov=src --cov-report=term-missing --junitxml=pytest-report.xml`

### Check Code Quality

`python -m flake8 src tests data`

## Important Notes

The frontend dashboard retrieves records through FastAPI. The backend must be running for the dashboard to retrieve live data.

Local application functionality has been demonstrated. Cloud deployment and live Google Cloud Storage verification should be documented separately once confirmed.

Virtual environments, credentials, generated SQLite databases, and sensitive configuration files should not be committed to GitHub.

## Conclusion

The frontend development and local backend integration were completed successfully. The dashboard provides an interactive and transparent way to analyze the relationship between small business loans and new business growth in Fulton County.

The project findings indicate that higher small business loan growth was not consistently associated with higher new business growth. This project demonstrates the integration of data analysis, visualization, API communication, ethical practices, and automated testing into a full-stack application.
