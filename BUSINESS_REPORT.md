
###  Business Report

# Business Report: Telco Customer Churn Prediction

## 1. Executive Summary
A telecom company is losing 26.5% of its customers. This project builds a Machine Learning system to predict which customers will leave, why they leave, and how much money can be saved by retaining them.

The best model can identify high-risk customers with high Recall, allowing the retention team to act before the customer cancels.

## 2. Business Problem
- Acquiring a new customer costs 5x more than retaining one.
- Churn reduces monthly recurring revenue (MRR) and increases marketing cost.
- The company was reacting after customers left, instead of preventing churn.

Objective: Predict churn 30 days before it happens and target the right customers with the right offer.

## 3. Data Overview
- Dataset: IBM Telco Customer Churn - 7,043 customers
- Period: Customer lifetime data
- Target: Churn (Yes = 1,864 customers, No = 5,179 customers)

## 4. Key Insights From Analysis

### 4.1 By Contract Type
| Contract | Churn Rate |
| Month-to-month | 42.7% |
| One year | 11.3% |
| Two year | 2.7% |
Insight: Contract length is the strongest protection against churn.

### 4.2 By Internet Service
| Service | Churn Rate |
| Fiber optic | 41.9% |
| DSL | 19.0% |
| No internet | 7.4% |
Insight: Fiber customers pay more but churn more - likely due to price and unmet expectations.

### 4.3 By Payment Method
| Method | Churn Rate |
| Electronic check | 45.3% |
| Mailed check | 19.1% |
| Bank transfer (automatic) | 16.6% |
| Credit card (automatic) | 15.2% |
**Insight:** Manual payment = higher churn. Automatic payment = higher loyalty.

### 4.4 By Tenure
- 0-12 months: Highest churn
- 49-72 months: Lowest churn
**Insight:** First year is critical. If a customer survives year 1, they are likely to stay.

## 5. Model Results
5 models were tested: Logistic Regression, Decision Tree, Random Forest, Gradient Boosting, XGBoost.

Evaluation was based on Precision, Recall, F1-Score, ROC-AUC, and PR-AUC - not just Accuracy, because the data is imbalanced.

Best model was selected on Validation set and confirmed on Test set.

Threshold Tuning:
- Default threshold 0.50 misses many churners.
- Tuned threshold 0.40 improves Recall and F1, which is better for business - it is cheaper to contact a few extra customers than to miss a churner.

## 6. Top Churn Drivers (Feature Importance)
1. Contract_Month-to-month
2. Tenure / TenureGroup
3. MonthlyCharges / HighMonthlyCharge
4. InternetService_Fiber optic
5. PaymentMethod_Electronic check
6. TechSupport_No
7. OnlineSecurity_No
8. NumAddOnServices (Low)
9. PaperlessBilling_Yes
10. SeniorCitizen

## 7. Business Recommendations

### Short-Term (0-30 days)
1. Create a High-Risk List weekly from the model (Probability > 0.40).
2. Call / SMS top 300 high-risk customers with a retention offer.
3. Offer: Move Month-to-month -> 1-year contract with 15% discount for 3 months + Free Tech Support.

### Medium-Term (1-3 months)
1. Auto-migrate Electronic Check users to automatic payment with a small incentive.
2. Bundle Online Security + Tech Support for Fiber Optic customers.
3. Onboarding program for new customers in first 90 days.

### Long-Term (3-12 months)
1. Deploy model as a weekly batch scoring job / dashboard.
2. A/B test different retention offers.
3. Monitor model drift monthly.

## 8. ROI Simulation
Assumptions used in notebook:
- Average Monthly Revenue per customer: $65
- Customer Lifetime if retained: 12 months
- Benefit per retained customer: $780
- Retention Offer Cost: $50 per contacted customer
- Campaign success rate on contacted churners: e.g. 30%

Formula:
- Benefit = Customers Retained x $780
- Cost = Customers Contacted x $50
- Net Benefit = Benefit - Cost
- ROI = (Net Benefit / Cost) x 100

Example from notebook logic: If 300 high-risk customers are contacted and 100 are retained, the campaign is highly profitable even after offer costs.

## 9. Risks & Limitations
- Model predicts probability, not certainty - some false positives will happen.
- External factors (competitor offers, network outage) are not in the dataset.
- Data is from one telecom - results may differ for other companies.
- Model needs retraining every 3-6 months as customer behaviour changes.

## 10. Conclusion
Churn is predictable and preventable. Contract type, tenure, charges, and service usage are clear signals. By using this model, the business can shift from reactive customer loss to proactive retention, save revenue, and improve customer lifetime value.
