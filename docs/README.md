# Capstone-Project_Fulton_County_Business_Growth
Project Overview

This project examines the relationship between small business loans and new business growth across communities in Fulton County, Georgia, from 2020 to 2022.

We chose Fulton County because it is where our school, Clark Atlanta University, is located. We wanted to better understand economic growth and business opportunities within our surrounding community.

Research Question

What is the relationship between small business loans and new business growth across communities in Fulton County, Georgia, from 2020 to 2022?

Our goal is to determine whether lending growth is associated with business growth.

Dataset

Our dataset comes from the Mastercard Inclusive Growth Score.

Location: Fulton County, Georgia

Years: 2020–2022

Census Tracts in cleaned data: 326

Cleaned records currently loaded: 977 (325 tracts have all three years)

Category: Economy

Indicators:

Small Business Loans

New Businesses

Dataset Source: https://app.inclusivegrowthscore.com/us

Team Members and Responsibilities

Member 1 – Augustus

Backend Developer

Clean and process the dataset.

Create the SQLite database.

Develop FastAPI endpoints.

Set up Google Cloud Storage.
Set your Google Cloud Storage bucket variable:
$env:GCS_BUCKET="your-bucket-name"

Test the backend.

Member 2 – Aijah

Frontend Developer

Create the Streamlit dashboard.

Create visualizations using Plotly.

Add year and census tract filters.

Connect the dashboard to FastAPI.

Set up GitHub Actions.

Test the frontend.

Both members will contribute to project planning, architecture design, and documentation.
Dashboard Features

The dashboard will include:

Bar chart comparing small business loans and new business growth.

Line chart showing growth trends from 2020 to 2022.

Scatter plot showing the relationship between the two indicators.

Year and census tract filters.

Correlation analysis.

API Endpoints

Method

Endpoint

Description

GET

/

Welcome message

GET

/data

Retrieve all data

GET

/data/{year}

Retrieve data by year

GET

/tract/{tract_id}

Retrieve data by census tract

POST

/upload

Upload dataset

Project Structure

data/ – Local Excel dataset

docs/ – Project proposal and peer review

diagrams/ – System architecture, data flow, and database schema

src/backend/ – Backend development


src/frontend/ – Frontend development

README.md – Project information

requirements.txt – Required Python libraries
Project Milestones

Phase

Tasks

Planning

Complete proposal, diagrams, and GitHub setup

Data Preparation

Clean and organize the dataset

Backend Development

Create database, API, and cloud storage

Frontend Development

Create dashboard and visualizations

Testing

Test the backend and frontend

Finalization

Complete documentation and final presentation

Setup Instructions

Clone the GitHub repository.

Open the project folder in VS Code.

Create and activate a virtual environment.

Install the required libraries:
Project Documentation

Project Proposal

Peer Review

System Architecture

Data Flow Diagram


Ethical Considerations

Our project uses aggregated census tract data to protect privacy. We will identify missing values, acknowledge potential biases, and follow Mastercard's data usage policies. We will also avoid making misleading conclusions because correlation does not mean causation.

Project Status

Finalization: FastAPI, SQLite, Cloud Storage routes, dashboard integration,
automated tests, and GitHub Actions are implemented. Verify live Cloud Storage
access and run final presentation checks before presenting.
