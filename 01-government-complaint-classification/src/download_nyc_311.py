"""Download an anonymized public NYC 311 complaint-routing dataset.

Source: NYC Open Data, 311 Service Requests from 2020 to Present
Dataset ID: erm2-nwe9
The dataset provides complaint type and responding agency. It is a US
benchmark for the routing prototype, not an Indian-government dataset.
"""
from pathlib import Path
import requests
import pandas as pd

URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.csv"
LIMIT = 50000


def main():
    params = {
        "$select": "complaint_type,descriptor,agency",
        "$where": "complaint_type IS NOT NULL AND agency IS NOT NULL",
        "$limit": LIMIT,
    }
    response = requests.get(URL, params=params, timeout=120)
    response.raise_for_status()
    out = Path("data/complaints.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(response.content)

    df = pd.read_csv(out).dropna(subset=["complaint_type", "agency"])
    descriptor = df["descriptor"].fillna("").astype(str).str.strip()
    df["complaint_text"] = (
        df["complaint_type"].astype(str).str.strip() + " " + descriptor
    ).str.strip()
    df["department"] = df["agency"].astype(str).str.strip()
    df = df[["complaint_text", "department"]]
    df = df[(df.complaint_text != "") & (df.department != "")]
    df = df.drop_duplicates().reset_index(drop=True)
    df.to_csv(out, index=False)
    print(f"Saved {len(df)} labelled examples to {out}")
    print("Departments:", df.department.nunique())
    print("Dataset: NYC 311 US benchmark; not Indian government complaint data.")
    print("Input uses the published complaint type and descriptor fields.")


if __name__ == "__main__":
    main()
