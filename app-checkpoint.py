import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import IsolationForest
import numpy as np

st.title("AI Accounting Dashboard")

uploaded_file = st.file_uploader("Upload CSV file with financial data", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Raw Data")
    st.dataframe(df)

    df["ROA"] = df["Net_Income"] / df["Total_Assets"]
    df["Debt_Ratio"] = df["Total_Liabilities"] / df["Total_Assets"]
    df["Profit_Margin"] = df["Net_Income"] / df["Revenue"]

    st.subheader("Financial Ratios")
    st.dataframe(df[["Year","ROA","Debt_Ratio","Profit_Margin"]])

    features = df[["Revenue", "Net_Income", "Total_Assets", "Total_Liabilities"]]
    iso = IsolationForest(contamination=0.1, random_state=42)
    df['Anomaly'] = iso.fit_predict(features)
    df['Anomaly_Label'] = df['Anomaly'].apply(lambda x: 'Risk' if x==-1 else 'Normal')

    st.subheader("Risk Detection")
    st.dataframe(df[["Year","Net_Income","Anomaly_Label"]])

    st.subheader("Revenue Growth")
    plt.figure()
    plt.plot(df["Year"], df["Revenue"], marker='o')
    plt.xlabel("Year")
    plt.ylabel("Revenue")
    st.pyplot(plt.gcf())

    st.subheader("Net Income with Risk Detection")
    plt.figure()
    colors = df['Anomaly_Label'].map({'Normal':'green', 'Risk':'red'})
    plt.scatter(df['Year'], df['Net_Income'], c=colors, s=100)
    plt.xlabel("Year")
    plt.ylabel("Net Income")
    st.pyplot(plt.gcf())

    X = df[["Year"]]
    y = df["Net_Income"]
    model = LinearRegression()
    model.fit(X, y)
    future_years = pd.DataFrame({"Year": [2024, 2025]})
    predictions = model.predict(future_years)
    
    st.subheader("Predicted Net Income")
    for year, pred in zip(future_years["Year"], predictions):
        st.write(f"{year}: {round(pred,2)}")
