
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

# Load model
model = joblib.load(
    "models/churn_model.joblib"
)

# Load model configuration
with open(
    "models/model_config.json",
    "r"
) as file:
    config = json.load(file)

threshold = config["threshold"]

st.title("Customer Churn Prediction System")

st.write(
    "Upload customer information to predict "
    "churn probabilities and risk categories."
)

uploaded_file = st.file_uploader(
    "Upload customer CSV",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Customer Data")

    st.dataframe(data.head())

    # Remove ID and target if present
    ids = (
        data["customerID"]
        if "customerID" in data.columns
        else pd.Series(
            np.arange(len(data))
        )
    )

    X_new = data.drop(
        columns=[
            "customerID",
            "Churn",
            "Actual_Churn",
            "Predicted_Churn",
            "Churn_Probability",
            "Risk_Category"
        ],
        errors="ignore"
    )

    # Predict probabilities
    probabilities = model.predict_proba(
        X_new
    )[:, 1]

    predictions = (
        probabilities >= threshold
    ).astype(int)

    # Risk categories
    risk = pd.cut(
        probabilities,
        bins=[-0.001, 0.30, 0.60, 1.001],
        labels=[
            "Low Risk",
            "Medium Risk",
            "High Risk"
        ]
    )

    results = pd.DataFrame({
        "customerID": ids,
        "Churn_Probability": probabilities,
        "Predicted_Churn": predictions,
        "Risk_Category": risk
    })

    st.subheader("Prediction Results")

    st.dataframe(results)

    st.metric(
        "High Risk Customers",
        int((risk == "High Risk").sum())
    )

    st.metric(
        "Predicted Churn Customers",
        int(predictions.sum())
    )

    csv = results.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Predictions",
        data=csv,
        file_name="customer_churn_predictions.csv",
        mime="text/csv"
    )
