import pandas as pd
import sqlite3
import numpy as np

def load_data():

    conn = sqlite3.connect(
        "data/crime.db"
    )

    return pd.read_sql(
        "SELECT * FROM crimes",
        conn
    )

def crime_by_type():

    df = load_data()

    return (
        df.groupby("Crm Cd Desc")
          .size()
          .sort_values(
              ascending=False
          )
    )

def arrest_rate():

    def arrest_rate():
    status = load_data()["Status Desc"]
    return status.isin(["Adult Arrest", "Juv Arrest"]).mean() * 100

def hotspots():

    df = load_data()

    return (
        df.groupby("LOCATION")
          .size()
          .sort_values(
              ascending=False
          )
          .head(10)
    )

def monthly_trends():

    df = load_data()

    df["Date Rptd"] = pd.to_datetime(df["Date Rptd"])

    return (
        df.groupby(df["Date Rptd"].dt.to_period("M")).size()
    )

def predict_crime():

    trend = monthly_trends()

    x = np.arange(len(trend))

    y = trend.values

    coeff = np.polyfit(x,y,1)

    future = np.arange(len(trend)+6)

    prediction = np.polyval(coeff,future )

    return prediction

def search_crime(crime_type):

    df = load_data()

    result = df[df["Crm Cd Desc"] == crime_type]

    return result.head(100)
