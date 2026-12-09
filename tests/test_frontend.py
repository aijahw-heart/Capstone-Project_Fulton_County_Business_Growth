import pandas as pd
import pytest
import requests
from streamlit.testing.v1 import AppTest


class FakeResponse:
    def __init__(self, records):
        self.records = records

    def raise_for_status(self):
        pass

    def json(self):
        return self.records


def mock_api(monkeypatch, data):
    records = data.to_dict("records")
    monkeypatch.setattr(
        requests, "get", lambda *args, **kwargs: FakeResponse(records)
    )


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "tract_id": [
            "13121000100",
            "13121000100",
            "13121000100",
            "13121000200"
        ],
        "county": ["Fulton County"] * 4,
        "state": ["Georgia"] * 4,
        "year": [2020, 2021, 2022, 2020],
        "loans_growth": [10.0, 20.0, 30.0, 40.0],
        "business_growth": [20.0, 10.0, -5.0, -10.0]
    })


@pytest.fixture
def dashboard(monkeypatch, sample_data):
    mock_api(monkeypatch, sample_data)
    app = AppTest.from_file("src/frontend/app.py")
    app.run(timeout=30)
    return app


# Test dashboard title
def test_dashboard_title(dashboard):
    assert dashboard.title[0].value == (
        "Fulton County Business Growth Dashboard"
    )
    assert len(dashboard.exception) == 0


# Test data loading
def test_data_loading(dashboard):
    assert dashboard.metric[0].value == "4"


# Test average loan growth
def test_loan_average(dashboard):
    assert dashboard.metric[1].value == "25.00%"


# Test average business growth
def test_business_average(dashboard):
    assert dashboard.metric[2].value == "3.75%"


# Test year filter
def test_year_filter(dashboard):
    dashboard.sidebar.selectbox[1].select(2020).run()
    assert dashboard.metric[0].value == "2"
    assert len(dashboard.exception) == 0


# Test census tract filter
def test_tract_filter(dashboard):
    dashboard.sidebar.selectbox[0].select(
        "13121000100"
    ).run()
    assert dashboard.metric[0].value == "3"
    assert len(dashboard.exception) == 0


# Test complete census tract filter
def test_complete_tracts(dashboard):
    dashboard.sidebar.checkbox[0].check().run()
    assert dashboard.metric[0].value == "3"
    assert len(dashboard.exception) == 0


# Test dashboard tabs
def test_dashboard_tabs(dashboard):
    assert dashboard.tabs[0].label == "Economic Analysis"
    assert dashboard.tabs[1].label == "Census Tract Data"
    assert dashboard.tabs[2].label == "Ethics Analysis"


# Test correlation
def test_correlation(dashboard, sample_data):
    correlation = sample_data["loans_growth"].corr(
        sample_data["business_growth"]
    )
    assert dashboard.metric[3].value == f"{correlation:.2f}"


# Test missing data
def test_empty_data(monkeypatch, sample_data):
    mock_api(monkeypatch, sample_data.iloc[0:0])
    app = AppTest.from_file("src/frontend/app.py")
    app.run()
    assert app.warning[0].value == "No data available."


# Test filters with no matching records
def test_no_matching_records(dashboard):
    dashboard.sidebar.selectbox[0].select(
        "13121000200"
    ).run()
    dashboard.sidebar.selectbox[1].select(2022).run()
    assert dashboard.warning[0].value == "No matching records."


# Test correlation with one record
def test_single_record(dashboard):
    dashboard.sidebar.selectbox[1].select(2022).run()
    assert dashboard.metric[0].value == "1"
    assert dashboard.metric[3].value == "N/A"


# Test dataset without complete census tracts
def test_incomplete_tracts(monkeypatch, sample_data):
    data = sample_data[sample_data["year"] == 2020]

    mock_api(monkeypatch, data)
    app = AppTest.from_file("src/frontend/app.py")
    app.run()
    assert app.warning[0].value == (
        "No census tracts have all three years."
    )


# Test large dataset
def test_large_dataset(monkeypatch, sample_data):
    data = pd.concat([sample_data] * 1000, ignore_index=True)

    mock_api(monkeypatch, data)
    app = AppTest.from_file("src/frontend/app.py")
    app.run()
    assert app.metric[0].value == "4000"
    assert len(app.exception) == 0
