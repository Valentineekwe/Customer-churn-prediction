# Telco Customer Churn Prediction

Predict which telecom customers are likely to churn (leave) so the business can retain them before they leave.

This project uses Machine Learning to predict churn, explain why customers leave, and calculate the business value of a retention campaign.

## Business Problem

Customer churn is expensive. It costs 5x more to acquire a new customer than to retain an existing one.

For a telecom company:
- Month-to-month customers churn at 42.7%
- 1-year contract customers churn at 11.3%
- 2-year contract customers churn at 2.7%
- Fiber Optic customers churn at 41.9% — the highest by internet service
- Customers paying with Electronic Check churn at 45.3% — the highest by payment method

The goal is to identify high-risk customers early and target them with retention offers.

## Dataset

File: WA_Fn-UseC_-Telco-Customer-Churn.csv  
Source: IBM Telco Customer Churn Dataset (Kaggle)  
Rows: 7,043 customers  
Columns:** 21 columns

Key columns:
- `customerID`, `gender`, `SeniorCitizen`, `Partner`, `Dependents`
- `tenure`, `PhoneService`, `MultipleLines`, `InternetService`
- `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`
- `Contract`, `PaperlessBilling`, `PaymentMethod`
- `MonthlyCharges`, `TotalCharges`
- `Churn` — Target (Yes / No)

Overall churn rate: ~26.5%

## Project Structure
customer-churn-prediction


## What Was Done

### 1. Data Cleaning
- Converted `TotalCharges` to numeric, handled 11 missing values
- Removed duplicate `customerID`s
- Checked missing values for all columns
- Checked duplicates and data types

### 2. Exploratory Data Analysis (EDA)
- Outlier analysis for `tenure`, `MonthlyCharges`, `TotalCharges` using boxplots
- Gender distribution
- Tenure distribution (many new customers with tenure 0-2 months)
- MonthlyCharges distribution
- Churn by Contract, PaymentMethod, InternetService
- Churn by Tenure Group, MonthlyCharges, SeniorCitizen
- Correlation heatmap

### 3. Feature Engineering
Created new features:
- `TenureGroup`: 0-12 Months, 13-24 Months, 25-48 Months, 49-72 Months
- `AvgMonthlySpend`: TotalCharges / tenure
- `NumAddOnServices`: Count of OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies
- `HighMonthlyCharge`: MonthlyCharges > median
- `LongTermContract`: Contract != Month-to-month
- `AutoPayment`: PaymentMethod is Bank transfer or Credit card
- `ChurnRiskSegment`: High / Medium / Low based on Contract + Tenure + Charges

### 4. Modelling
Train / Validation / Test split: 60% / 20% / 20% with stratification

Preprocessing Pipeline:
- Numeric: Median imputation + StandardScaler
- Categorical: Most Frequent imputation + OneHotEncoder (handle_unknown=ignore)

Models compared:
- Logistic Regression
- Decision Tree
- Random Forest
- Gradient Boosting
- XGBoost

Class imbalance handled with SMOTE on training data only.

### 5. Evaluation
Metrics used: Accuracy, Precision, Recall, F1, ROC-AUC, PR-AUC

Best model selected by F1 / ROC-AUC on validation set.

Threshold tuning: Tested thresholds from 0.20 to 0.80 on validation set. Selected 0.40 as the best balance between Precision and Recall for retention use case.

Final evaluation on Test set with Classification Report and Confusion Matrix.

### 6. Business Output
- Top 10 churn predictors (Feature Importance)
- `predict_churn()` function to predict for a single new customer
- Retention ROI simulation: Customers retained, Campaign Cost, Benefit, Net Benefit, ROI %

## How To Run

### Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/telco-customer-churn.git
cd telco-customer-churn
