import streamlit as st
import pandas as pd
import plotly.express as px
import requests

BASE_URL = "http://localhost:8000"

st.set_page_config(page_title="Fulton County Business Growth", layout="wide")

st.title("Fulton County Business Growth Dashboard")

st.write("The Relationship Between Small Business Loans "
    "and New Business Growth (2020-2022)")

st.write("Source: Mastercard Inclusive Growth Score")

# Fetch data from FastAPI
def fetch_api_data():
    try:
        response = requests.get(f"{BASE_URL}/data", timeout=10)
        response.raise_for_status()
        return pd.DataFrame(response.json())
    except (requests.RequestException, ValueError):
        st.error("Unable to connect to the API.")
        return pd.DataFrame()

# Load data
df = fetch_api_data()

if df.empty:
    st.warning("No data available.")
    st.stop()

# Keep research years
df = df[df["year"].isin([2020, 2021, 2022])]

# Check missing values
missing_values = df.isnull().sum()

# Remove missing values and duplicates
df = df.dropna()
df = df.drop_duplicates()
if df.empty:
    st.warning("No complete records available.")
    st.stop()

# Create lists of census tracts and years
tract_list = sorted(df["tract_id"].unique().tolist())
year_list = sorted(df["year"].unique().tolist())

# Sidebar filters
st.sidebar.header("Filters")
selected_tract = st.sidebar.selectbox("Select Census Tract", ["All"] + tract_list)
selected_year = st.sidebar.selectbox( "Select Year", ["All"] + year_list)

# Find census tracts with all three years
tract_counts = df.groupby("tract_id")["year"].nunique()
complete_tracts = tract_counts[tract_counts == 3].index
complete_df = df[df["tract_id"].isin(complete_tracts)]

# Bias mitigation option
complete_only = st.sidebar.checkbox( "Use Census Tracts with All Three Years")

# Filter data
filtered_df = df.copy()

if complete_only:
    filtered_df = complete_df.copy()

if selected_tract != "All":
    filtered_df = filtered_df[
        filtered_df["tract_id"] == selected_tract]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["year"] == selected_year]

if filtered_df.empty:
    st.warning("No matching records.")
    st.stop()

# Summary statistics
st.subheader("Economic Summary")

col1, col2, col3 = st.columns(3)

loan_avg = filtered_df["loans_growth"].mean()
business_avg = filtered_df["business_growth"].mean()

col1.metric("Total Records", len(filtered_df))
col2.metric("Average Loan Growth", f"{loan_avg:.2f}%")
col3.metric("Average Business Growth", f"{business_avg:.2f}%")

# Display dataset
st.subheader("Census Tract Data")

st.dataframe(filtered_df)

# Calculate average growth by year
average_df = filtered_df.groupby("year")[
    ["loans_growth", "business_growth"]
].mean().reset_index()

# Bar chart
st.subheader("Average Growth by Year")

fig = px.bar(average_df,x="year",y=["loans_growth", "business_growth"],
    barmode="group",labels={"year": "Year",
        "value": "Growth (%)",
        "variable": "Economic Indicator"})

fig.update_xaxes(type="category")
st.plotly_chart(fig)

# Line graph
st.subheader("Growth Trends Over Time")
fig = px.line(average_df,x="year",y=["loans_growth", "business_growth"],
    markers=True,labels={"year": "Year","value": "Growth (%)",
                         "variable": "Economic Indicator"})

fig.update_xaxes(type="category")
st.plotly_chart(fig)

# Scatter plot
st.subheader("Small Business Loans vs. New Business Growth")

fig = px.scatter(filtered_df, x="loans_growth",
    y="business_growth", color="year",
    hover_data=["tract_id"],labels={"loans_growth": "Small Business Loan Growth (%)",
        "business_growth": "New Business Growth (%)"})
st.plotly_chart(fig)

# Correlation analysis
st.subheader("Correlation Analysis")
correlation = filtered_df["loans_growth"].corr(
    filtered_df["business_growth"])

if pd.isna(correlation):
    st.write("Not enough variation to calculate correlation.")

else:
    st.write(f"Correlation: {correlation:.2f}")
    if correlation > 0:
        st.write("Positive correlation.")

    elif correlation < 0:
        st.write("Negative correlation.")
    else:
        st.write("No linear correlation.")

st.info("Correlation does not prove causation.")

# Download filtered data
st.subheader("Download Data")

st.download_button(label="Download CSV",
    data=filtered_df.to_csv(index=False),file_name="fulton_county_filtered.csv",
    mime="text/csv")

# Ethical data practices
st.subheader("Ethics Analysis")
st.write("Missing Values Received from API:")
st.dataframe(missing_values)

st.write(f"Total Census Tracts: {df['tract_id'].nunique()}")

st.write(f"Census Tracts with All Three Years: " 
         f"{len(complete_tracts)}")

# Census tract representation
representation = df.groupby("year")["tract_id"].nunique().reset_index()

fig = px.bar(representation,x="year", y="tract_id",
    title="Census Tract Representation by Year",
    labels={"year": "Year","tract_id": "Number of Census Tracts"})

fig.update_xaxes(type="category")
st.plotly_chart(fig)

# Bias mitigation comparison
st.subheader("Bias Mitigation")
if complete_df.empty:
    st.warning("No census tracts have all three years.")

else:
    ethics_df = pd.DataFrame({
        "Group": ["All Records","Complete Census Tracts"],
        "Loan Growth": [df["loans_growth"].mean(),complete_df["loans_growth"].mean()],
        "Business Growth": [df["business_growth"].mean(),
            complete_df["business_growth"].mean()]})

    fig = px.bar(ethics_df,x="Group",
        y=["Loan Growth", "Business Growth"],
        barmode="group",labels={"value": "Average Growth (%)"})
    st.plotly_chart(fig)

st.write("Comparing census tracts with complete data helps "
    "identify potential bias caused by missing observations.")

# Privacy and transparency
st.subheader("Privacy and Transparency")

st.write("The dataset uses aggregated census tract information. "
    "Missing values are not replaced with zero, and negative "
    "growth values are preserved.")

st.caption("Averages represent census tract observations, "
    "not official countywide growth rates.")
