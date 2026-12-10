# Project Foresight
## Demand & Inventory Intelligence System

### 1. Project Introduction

Project Foresight is a data-driven demand forecasting and inventory intelligence system designed to help businesses improve demand planning, monitor inventory levels, and identify potential stock risks.

The project uses historical sales data, product information, inventory records, and calendar events to forecast future product demand and classify inventory risk.

Machine learning techniques, particularly the XGBoost regression algorithm, are used to generate demand predictions. An interactive Streamlit dashboard presents forecasting results, inventory risk insights, and model performance in an accessible format.

### 2. Project Objectives

- Analyze historical product sales patterns.
- Prepare and integrate sales, product, inventory, and calendar datasets.
- Develop a machine learning model to forecast product demand.
- Compare forecasting performance against a baseline model.
- Identify high-risk and low-risk inventory items.
- Build an interactive dashboard for business monitoring.
- Support better inventory planning and replenishment decisions.

### 3. Technology Stack

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn, XGBoost
- **Data Visualization:** Matplotlib, Plotly
- **Dashboard:** Streamlit
- **Development Environment:** Visual Studio Code
- **Data Storage:** CSV files


### 4. Dataset Description

The project uses four primary datasets:

| Dataset | Description |
|---|---|
| Sales Data | Daily product sales, revenue, price and promotion information |
| SKU Master | Product details, categories, cost prices and selling prices |
| Inventory Data | Current stock, incoming orders, safety stock and supplier lead times |
| Calendar Data | Dates, holidays, seasons and promotional events |

#### Dataset Overview

- Historical sales records: 36,550
- Products used for integrated analysis: 50 SKUs
- Inventory records after matching: 1,200
- Calendar records: 731 days
- Historical period: January 2024 – December 2025

The datasets were inspected and cleaned before integration. Original raw datasets were preserved, and prepared datasets were stored separately.

### 5. Data Cleaning and Preparation

The raw datasets were inspected for missing values, duplicate records, inconsistent data types, and data quality issues.

The following preparation activities were completed:

1. Converted sales dates and product launch dates into datetime format.
2. Checked sales records for duplicate SKU-date combinations.
3. Verified revenue calculations against units sold multiplied by selling price.
4. Investigated negative product gross margins and preserved valid recorded values.
5. Matched inventory records with the 50 SKUs available in the sales and product master datasets.
6. Prepared missing calendar holiday and promotion labels.
7. Integrated sales, product, calendar, and monthly inventory information into a master dataset.

#### Data Integration Results

- Integrated dataset: 36,550 rows
- Unique products: 50 SKUs
- Total columns: 30
- Missing values after integration: 0

The monthly inventory snapshots were aligned with daily sales records using a month-level key. This assumes that each monthly snapshot represents inventory available at the beginning of that month.

### 6. Feature Engineering

Feature engineering was performed to help the machine learning model identify historical sales patterns and demand trends.

The following features were created:

#### Date Features
- Day of the month
- Day of the week
- Month
- Weekend indicator

#### Historical Sales Features
- Sales lag 1 day
- Sales lag 7 days
- Sales lag 14 days
- 7-day rolling average sales
- 30-day rolling average sales

#### Inventory Features
- Stock coverage ratio
- Stock below safety stock indicator
- Current stock
- On-order quantity
- Supplier lead time
- Safety stock

Rolling averages were calculated using previous sales observations to avoid including the current day's actual sales in the historical averages.

Initial rows with unavailable lag and rolling features were excluded from model training.

### 7. Model Development

A machine learning regression approach was implemented to predict daily product demand.

#### Baseline Model

A weekly-naive baseline model was created using sales from seven days earlier (`sales_lag_7`) as the prediction.

#### XGBoost Model

The XGBoost regression algorithm was trained using historical sales, calendar, promotion, and inventory features.

Key parameters:
- Number of estimators: 500
- Maximum depth: 6
- Learning rate: 0.05
- Objective: Squared error
- Random state: 42

#### Training and Testing Strategy

The dataset was divided chronologically:

- Training period: January 2024 – September 2025
- Testing period: October 2025 – December 2025
- Training records: 30,450
- Testing records: 4,600

### 8. Model Performance Evaluation

The models were evaluated using Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and Weighted Absolute Percentage Error (WAPE).

| Model | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| Baseline | 3.81 | 4.99 | 31.83% |
| XGBoost | 2.73 | 3.54 | 22.80% |

XGBoost achieved better performance than the baseline model across all three evaluation metrics.

The XGBoost model reduced WAPE by approximately 28.4% relative to the baseline.

The evaluation represents one-day-ahead predictions using previously observed actual sales. It should not be interpreted as a fully validated three-month-ahead forecasting result.

### 9. Inventory Risk Analysis

An inventory risk analysis system was developed to identify products that may require replenishment attention.

The analysis considered:

- Current stock levels
- Incoming orders
- Average daily demand
- Supplier lead times
- Safety stock
- Reorder points

#### Risk Assessment

Inventory risk was assessed by comparing available stock coverage against supplier lead-time demand and safety stock requirements.

#### Results

| Risk Category | Number of SKUs |
|---|---:|
| High Risk | 9 |
| Low Risk | 41 |
| Total | 50 |

#### Business Recommendations

1. Prioritize the 9 high-risk SKUs for inventory review.
2. Monitor supplier lead times and incoming orders.
3. Review reorder requirements regularly.
4. Maintain appropriate safety stock levels.
5. Continue monitoring low-risk products to prevent future shortages.

### 10. Interactive Dashboard Development

An interactive dashboard was developed using Streamlit to present forecasting results and inventory insights.

#### Dashboard Features

1. **Project Overview**
   - Total number of SKUs
   - High-risk and low-risk inventory counts
   - Total predicted demand over 30 days

2. **Inventory Risk Analysis**
   - Risk category distribution
   - Detailed inventory risk table
   - High-risk SKU recommendations

3. **Future Demand Forecast**
   - Daily predicted demand visualization
   - 30-day forecast overview
   - SKU-level demand forecasting

4. **Model Performance**
   - Baseline and XGBoost comparison
   - MAE, RMSE and WAPE metrics

5. **Report Download**
   - Downloadable high-risk inventory CSV report

#### Dashboard Technology

The dashboard was built using Python, Streamlit, Pandas and Matplotlib.

### 11. Future Demand Forecasting

A recursive forecasting approach was implemented to predict demand for the next 30 days for all 50 SKUs.

**Forecast Details**
- Forecast period: January 1–30, 2026
- Forecast horizon: 30 days
- Products forecasted: 50 SKUs
- Forecast records: 1,500
- Forecast algorithm: XGBoost

**Forecast Assumptions**
- Future promotional activity was assumed to be zero.
- Future holidays were assumed to be zero.
- The latest available inventory snapshot was held constant.
- Previous predicted sales values were used to generate subsequent lag features.

### 12. Business Insights and Recommendations

The project provides the following business insights:

1. XGBoost performed better than the weekly-naive baseline.
2. Historical rolling sales averages were important prediction features.
3. Promotional activity had a substantial influence on model predictions.
4. Nine SKUs were identified as high-risk inventory items.
5. Inventory risk monitoring can help businesses prioritize replenishment decisions.

**Recommendations**
- Prioritize high-risk products for stock reviews.
- Improve supplier and replenishment planning.
- Monitor promotional activity when forecasting demand.
- Review forecast performance regularly.
- Update inventory information as new snapshots become available.

### 13. Project Limitations and Future Enhancements

**Current Limitations**
- The dataset covers only 50 integrated SKUs.
- The inventory data is available at monthly intervals.
- Future promotions and holidays are assumed to be zero.
- The 30-day recursive forecast has not been independently validated.
- Model evaluation currently represents one-day-ahead predictions.

**Future Enhancements**
- Incorporate updated sales and inventory data.
- Evaluate additional forecasting algorithms such as Random Forest, LightGBM and Prophet.
- Validate multi-step forecasting performance.
- Improve holiday and promotional demand forecasting.
- Develop automated inventory replenishment recommendations.
- Deploy the dashboard for wider business access.

### 14. Conclusion

Project Foresight demonstrates how data analytics and machine learning can support demand forecasting and inventory risk monitoring.

The project successfully integrates sales, product, calendar and inventory information to generate demand predictions and identify potentially risky inventory items.

The XGBoost model achieved a WAPE of 22.80%, compared with 31.83% for the baseline model.

The Streamlit dashboard provides an interactive interface for exploring forecasts, monitoring inventory risks and reviewing model performance.

Overall, Project Foresight establishes a foundation for more informed demand planning and inventory management decisions.

---

**End of Project Report**