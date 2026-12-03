# Capstone Project Proposal

## The Relationship Between Small Business Loans and New Business Growth in Fulton County, Georgia (2020–2022)

Course:CIS 301 – Advanced Programming

Team Members: Aijah and Augustus

## 1. Project Overview and Goals

The purpose of our project is to examine the relationship between small business loans and new business growth across communities in Fulton County, Georgia, from 2020 to 2022. We chose Fulton County because it is where our school, Clark Atlanta University, is located. We wanted to better understand economic growth and business opportunities within our surrounding community.

We selected these years because they cover the COVID-19 pandemic and the beginning of economic recovery, when many small businesses faced financial challenges.

## 2. Research Question

What is the relationship between small business loans and new business growth across communities in Fulton County, Georgia, from 2020 to 2022?

Our goal is to determine whether lending growth is associated with business growth. Our findings could help business owners, community organizations, residents, and policymakers better understand local economic conditions.

## 3. Dataset Selection

Our dataset comes from the Mastercard Inclusive Growth Score. It contains 981 records representing 327 census tracts in Fulton County, Georgia, from 2020 to 2022.

We selected two indicators from the Economy category: Small Business Loans and New Businesses. These indicators allow us to compare growth in small business lending with net new business growth across different communities.

We selected this dataset because financial access and business development are important parts of economic growth.

## 4. Technical Architecture

Our project will use Python as the main programming language. Pandas will be used to clean and process the dataset. SQLite will store the processed data, and Google Cloud Storage will be used for dataset storage and backup.

FastAPI will allow the frontend to retrieve information from the database. Streamlit and Matplotlib will be used to create an interactive dashboard. GitHub will support collaboration and version control, while GitHub Actions will automate application testing.

## 5. Dashboard Design

Our dashboard will include three visualizations: a bar chart comparing growth percentages, a line chart showing changes over time, and a scatter plot showing the relationship between lending growth and business growth.

Users will be able to filter the data by year and census tract. We will also calculate correlation coefficients to determine the strength and direction of the relationship between the two indicators.

## 6. Data Management

The original dataset is stored in an Excel file. We will use Pandas to select the necessary columns, identify missing values, remove duplicates, and organize the data.

The cleaned data will be stored in SQLite and retrieved through FastAPI. Google Cloud Storage will provide backup storage for the dataset.

## 7. Ethical Considerations

Our dataset uses aggregated census tract information to protect individual privacy. We will follow Mastercard's data usage policies, acknowledge potential biases, and document missing values. We will also avoid misleading conclusions because correlation does not mean causation.

## 8. Team Roles and Responsibilities

**Member 1 – Backend Developer**

Responsible for data cleaning, SQLite, FastAPI, Google Cloud Storage, and backend testing.

**Member 2 – Frontend Developer**

Responsible for Streamlit, Matplotlib visualizations, dashboard filters, frontend testing, and GitHub Actions.

Both members will contribute to project planning, architecture design, and documentation while maintaining separate coding responsibilities.

## 9. Measurable Objectives

- Analyze two economic indicators across 327 census tracts.
- Examine economic growth from 2020 to 2022.
- Develop at least four functional API endpoints.
- Create three dashboard visualizations.
- Implement year and census tract filters.
- Calculate correlation coefficients.
- Implement automated testing using GitHub Actions.

## Reference

Mastercard Center for Inclusive Growth. Inclusive Growth Score.

https://app.inclusivegrowthscore.com/us
