import os
import pandas as pd


def clean_and_prepare_data():

    script_dir = os.path.dirname(os.path.abspath(__file__))
    raw_path = os.path.abspath(
        os.path.join(script_dir, "../../Capstone-Project_Fulton_County_Business_Growth", "data", "fulton_county.xlsx")
    )
    clean_path = os.path.abspath(
        os.path.join(script_dir, "../../Capstone-Project_Fulton_County_Business_Growth", "data", "cleaned_fulton_county.csv")
    )

    print("Loading data from:", raw_path)


    df = pd.read_csv(raw_path, sep="\t", skiprows=1)


    df.columns = df.columns.str.strip()


    df_filtered = df[
        [
            "Census Tract FIPS code",
            "County",
            "State",
            "Year",
            "Growth",
            "Inclusion",
        ]
    ].copy()


    df_filtered.columns = [
        "tract_id",
        "county",
        "state",
        "year",
        "loans_growth",
        "business_growth",
    ]


    df_filtered.drop_duplicates(inplace=True)
    df_filtered.dropna(inplace=True)


    df_filtered.to_csv(clean_path, index=False)
    print("Data cleaned and saved successfully to:", clean_path)


if __name__ == "__main__":
    clean_and_prepare_data()