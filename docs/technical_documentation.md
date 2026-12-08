# PROJECT FORESIGHT
## Demand & Inventory Intelligence System

### 1. Project Overview
Project Foresight is a data-driven system designed to analyze historical sales, forecast future demand, identify inventory risks, and recommend replenishment quantities.

### 2. Core Modules
- Data preparation and cleaning
- Historical sales analysis
- Future demand forecasting
- Inventory risk classification
- Inventory replenishment recommendations
- Interactive Streamlit dashboard

### 3. Technology Stack
- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- CSV-based data storage

### 4. Project Structure
- data/: Raw and processed datasets
- src/: Python processing and analysis scripts
- reports/: Generated analytical reports
- dashboard/: Streamlit dashboard
- docs/: Project documentation

### 5. Inventory Intelligence
The system calculates:
- Average daily demand
- Days of stock remaining
- Lead-time demand
- Safety stock
- Reorder point
- Inventory risk
- Recommended order quantity
- Replenishment urgency and action

### 6. Demand Forecasting
The forecasting module generates predicted sales for future dates and individual SKUs.

### 7. Outputs
- Future sales forecast
- Inventory risk analysis
- Inventory recommendations
- Interactive dashboard visualizations

### 8. How to Run
Activate the project virtual environment and run:

python src/inventory_risk_analysis.py
python src/inventory_recommendations.py
streamlit run dashboard/app.py

### 9. Project Status
Core demand forecasting, inventory risk analysis, replenishment recommendations, and dashboard modules have been developed.
