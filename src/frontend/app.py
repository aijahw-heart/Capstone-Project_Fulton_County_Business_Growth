import streamlit as st
import pandas as pd
import plotly.express as px
import requests

# Page configuration
st.set_page_config(
    page_title="Fulton County Business Growth",
    layout="wide"
)
st.title("Fulton County Business Growth Dashboard")
st.caption("Small Business Loans and New Business Growth (2020-2022)")
st.caption("Source: Mastercard Inclusive Growth Score")

# FastAPI integration
BASE_URL = "http://localhost:8000"


def fetch_api_data():
    try:
        response = requests.get(f"{BASE_URL}/data", timeout=10)
        response.raise_for_status()
        return pd.DataFrame(response.json())
    except (requests.RequestException, ValueError):
        st.error("Unable to connect to the API.")
        return pd.DataFrame()


# Load cleaned CSV
df = pd.read_csv(
    "data/cleaned_fulton_county.csv",
    dtype={"tract_id": str}
)

# Use when FastAPI is completed
# df = fetch_api_data()

# Check if data is available
if df.empty:
    st.warning("No data available.")
    st.stop()

# Check data quality
missing_values = df.isnull().sum()
duplicates = df.duplicated().sum()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

tract_list = sorted(df["tract_id"].unique())
year_list = sorted(df["year"].unique())

selected_tract = st.sidebar.selectbox(
    "Select Census Tract", ["All"] + tract_list
)

selected_year = st.sidebar.selectbox(
    "Select Year", ["All"] + year_list
)

# Find census tracts with all three years
tract_counts = df.groupby("tract_id")["year"].nunique()
complete_tracts = tract_counts[tract_counts == 3].index
complete_df = df[df["tract_id"].isin(complete_tracts)]

complete_only = st.sidebar.checkbox(
    "Use Census Tracts with All Three Years"
)

# Filter data
filtered_df = df

if complete_only:
    filtered_df = complete_df

if selected_tract != "All":
    filtered_df = filtered_df[
        filtered_df["tract_id"] == selected_tract
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["year"] == selected_year
    ]

if filtered_df.empty:
    st.warning("No matching records.")
    st.stop()

# Summary statistics
loan_avg = filtered_df["loans_growth"].mean()
business_avg = filtered_df["business_growth"].mean()
correlation = filtered_df["loans_growth"].corr(
    filtered_df["business_growth"]
)

st.subheader("Economic Summary")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", len(filtered_df))
col2.metric("Average Loan Growth", f"{loan_avg:.2f}%")
col3.metric("Average Business Growth", f"{business_avg:.2f}%")

if pd.isna(correlation):
    col4.metric("Correlation", "N/A")
else:
    col4.metric("Correlation", f"{correlation:.2f}")

st.caption("Averages represent census tract observations.")

# Dashboard tabs
tab1, tab2, tab3 = st.tabs([
    "Economic Analysis",
    "Census Tract Data",
    "Ethics Analysis"
])

# Average growth by year
average_df = filtered_df.groupby("year")[
    ["loans_growth", "business_growth"]
].mean().reset_index()

average_df = average_df.rename(columns={
    "loans_growth": "Loan Growth",
    "business_growth": "Business Growth"
})

# Graph labels
labels = {
    "year": "Year",
    "value": "Growth (%)",
    "variable": "Economic Indicator"
}

# TAB 1: Economic Analysis
with tab1:
    chart1, chart2 = st.columns(2)

    # Bar chart
    with chart1:
        fig = px.bar(
            average_df,
            x="year",
            y=["Loan Growth", "Business Growth"],
            title="Average Growth by Year",
            barmode="group",
            color_discrete_sequence=["crimson", "gold"],
            labels=labels
        )
        fig.update_xaxes(type="category")
        st.plotly_chart(fig, use_container_width=True)

    # Line graph
    with chart2:
        fig = px.line(
            average_df,
            x="year",
            y=["Loan Growth", "Business Growth"],
            title="Growth Trends Over Time",
            markers=True,
            color_discrete_sequence=["crimson", "gold"],
            labels=labels)
        fig.update_xaxes(type="category")
        st.plotly_chart(fig, use_container_width=True)

    # Scatter plot
    scatter_df = filtered_df.copy()
    scatter_df["year"] = scatter_df["year"].astype(str)

    fig = px.scatter(
        scatter_df,
        x="loans_growth",
        y="business_growth",
        color="year",
        title="Small Business Loans vs. New Business Growth",
        color_discrete_sequence=["crimson", "gold", "navy"],
        category_orders={"year": ["2020", "2021", "2022"]},
        hover_data=["tract_id"],
        labels={
            "loans_growth": "Loan Growth (%)",
            "business_growth": "Business Growth (%)",
            "year": "Year",
            "tract_id": "Census Tract"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

    # Correlation analysis
    st.subheader("Correlation Analysis")

    if pd.isna(correlation):
        result = "Not enough variation to calculate correlation."
    elif correlation > 0:
        result = "Positive correlation."
    elif correlation < 0:
        result = "Negative correlation."
    else:
        result = "No linear correlation."

    st.info(result + " Correlation does not prove causation.")

# TAB 2: Census Tract Data
with tab2:
    display_df = filtered_df.rename(columns={
        "id": "ID",
        "tract_id": "Census Tract",
        "county": "County",
        "state": "State",
        "year": "Year",
        "loans_growth": "Loan Growth (%)",
        "business_growth": "Business Growth (%)"
    })

    st.dataframe(
        display_df,
        hide_index=True,
        use_container_width=True
    )

    # Download filtered data
    st.download_button(
        "Download CSV",
        filtered_df.to_csv(index=False),
        file_name="fulton_county_filtered.csv",
        mime="text/csv"
    )

# TAB 3: Ethics Analysis
with tab3:
    st.subheader("Data Quality Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Missing Values", int(missing_values.sum()))
    col2.metric("Duplicate Records", int(duplicates))
    col3.metric("Total Census Tracts", df["tract_id"].nunique())
    col4.metric("Complete Census Tracts", len(complete_tracts))

    st.dataframe(
        missing_values.to_frame("Missing Values"),
        use_container_width=True
    )
    st.caption("Data quality counts are based on the cleaned CSV.")

    # Census tract representation
    representation = df.groupby("year")[
        "tract_id"
    ].nunique().reset_index()

    fig = px.bar(
        representation,
        x="year",
        y="tract_id",
        title="Census Tract Representation by Year",
        color_discrete_sequence=["navy"],
        text="tract_id",
        labels={
            "year": "Year",
            "tract_id": "Number of Census Tracts"
        }
    )
    fig.update_xaxes(type="category")
    st.plotly_chart(fig, use_container_width=True)

    # Bias mitigation
    st.subheader("Bias Mitigation")

    if complete_df.empty:
        st.warning("No census tracts have all three years.")
    else:
        ethics_df = pd.DataFrame({
            "Group": ["All Records", "Complete Census Tracts"],
            "Loan Growth": [
                df["loans_growth"].mean(),
                complete_df["loans_growth"].mean()
            ],
            "Business Growth": [
                df["business_growth"].mean(),
                complete_df["business_growth"].mean()
            ]
        })

        fig = px.bar(
            ethics_df,
            x="Group",
            y=["Loan Growth", "Business Growth"],
            barmode="group",
            color_discrete_sequence=["crimson", "gold"],
            labels=labels
        )
        st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Complete census tracts improve consistency "
        "but do not eliminate all potential bias."
    )

    # Privacy and transparency
    st.subheader("Privacy and Transparency")
    st.info(
        "The dashboard uses aggregated census tract data. "
        "Ethics statistics represent all available research years."
    )
