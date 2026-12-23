import pandas as pd

df = pd.read_csv("data/crime_sample.csv")

print(df.head())
print(df.columns.tolist())


columns = [
    "DR_NO",
    "Date Rptd",
    "AREA",
    "Crm Cd Desc",
    "LOCATION",
    "Status Desc",
    "Rpt Dist No",
    "LAT",
    "LON"
]

df = df[columns]

df = df.dropna()
df["LOCATION"] = df["LOCATION"].str.split().str.join(" ")
df["Date Rptd"] = pd.to_datetime(df["Date Rptd"])

df.to_csv(
    "data/clean_crimes.csv",
    index=False
)

import sqlite3

conn = sqlite3.connect("data/crime.db")

df = pd.read_csv("data/clean_crimes.csv")

df.to_sql(
    "crimes",
    conn,
    if_exists="replace",
    index=False
)

