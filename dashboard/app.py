import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# FORESIGHT | DEMAND & INVENTORY INTELLIGENCE
# =========================================================

st.set_page_config(
    page_title="FORESIGHT | Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():

    files = {
        "risk": "inventory_risk_analysis.csv",
        "forecast": "future_sales_forecast.csv",
        "metrics": "model_metrics.csv"
    }

    result = {}

    for key, filename in files.items():
        path = REPORTS_DIR / filename

        if path.exists():
            result[key] = pd.read_csv(path)
        else:
            result[key] = pd.DataFrame()

    if not result["forecast"].empty:
        if "Date" in result["forecast"].columns:
            result["forecast"]["Date"] = pd.to_datetime(
                result["forecast"]["Date"],
                errors="coerce"
            )

    return result


data = load_data()

risk = data["risk"]
forecast = data["forecast"]
metrics = data["metrics"]

# =========================================================
# FORECAST COLUMN DETECTION
# =========================================================

forecast_col = None

if not forecast.empty:

    candidates = [
        "Predicted_Sales",
        "Predicted_Units",
        "Forecast",
        "Forecast_Units",
        "Predicted_Units_Sold",
        "Predicted"
    ]

    for col in candidates:
        if col in forecast.columns:
            forecast_col = col
            break

    if forecast_col is None:
        numeric_cols = forecast.select_dtypes(
            include="number"
        ).columns.tolist()

        if numeric_cols:
            forecast_col = numeric_cols[-1]

# =========================================================
# CALCULATIONS
# =========================================================

total_skus = (
    risk["SKU"].nunique()
    if "SKU" in risk.columns else 0
)

if "Inventory_Risk" in risk.columns:

    risk_labels = (
        risk["Inventory_Risk"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    high_items = risk[risk_labels == "high risk"]
    low_items = risk[risk_labels == "low risk"]

else:
    high_items = pd.DataFrame()
    low_items = pd.DataFrame()

high_count = len(high_items)
low_count = len(low_items)

forecast_total = (
    forecast[forecast_col].sum()
    if forecast_col else 0
)

risk_rate = (
    high_count / total_skus * 100
    if total_skus else 0
)

# =========================================================
# PREMIUM DARK UI
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --background: #070b14;
    --surface: #0d1422;
    --surface2: #111c2e;
    --border: #1d2b43;
    --blue: #38bdf8;
    --purple: #a78bfa;
    --green: #34d399;
    --red: #fb7185;
    --text: #f1f5f9;
    --muted: #91a2ba;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--background);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(7, 11, 20, 0.85);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101a2c, #080e19);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: #dce7f7;
}

.block-container {
    max-width: 1550px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

#MainMenu, footer {
    visibility: hidden;
}

.brand {
    color: var(--blue);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 10px;
}

.hero-title {
    color: #ffffff;
    font-size: clamp(30px, 4vw, 43px);
    font-weight: 900;
    letter-spacing: -1.8px;
    line-height: 1.15;
}

.hero-subtitle {
    color: var(--muted);
    font-size: 14px;
    margin-top: 9px;
    margin-bottom: 28px;
}

.live-status {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    background: rgba(52, 211, 153, 0.08);
    color: #6ee7b7;
    border: 1px solid rgba(52, 211, 153, 0.2);
    padding: 7px 12px;
    border-radius: 30px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.4px;
    margin-bottom: 20px;
}

.section-title {
    color: #eaf2ff;
    font-size: 17px;
    font-weight: 800;
    margin: 18px 0 13px 0;
}

.section-caption {
    color: var(--muted);
    font-size: 12px;
    margin-top: -7px;
    margin-bottom: 15px;
}

.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 15px;
    margin: 15px 0 28px 0;
}

.kpi-card {
    position: relative;
    overflow: hidden;
    min-height: 155px;
    padding: 21px;
    border-radius: 17px;
    background: linear-gradient(145deg, #142239, #0c1423 75%);
    border: 1px solid var(--accent);
    box-shadow: inset 0 0 28px var(--glow);
    transition: all 0.25s ease;
    animation: rise 0.65s ease both;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 35px var(--glow);
}

.kpi-card:after {
    content: "";
    position: absolute;
    right: -35px;
    top: -45px;
    width: 125px;
    height: 125px;
    background: var(--accent);
    opacity: 0.15;
    filter: blur(42px);
    border-radius: 50%;
}

.kpi-top {
    display: flex;
    align-items: center;
    gap: 10px;
}

.kpi-icon {
    font-size: 23px;
    color: var(--accent);
}

.kpi-label {
    color: #b8c8df;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.2px;
}

.kpi-value {
    color: white;
    font-size: clamp(25px, 3vw, 35px);
    font-weight: 900;
    letter-spacing: -1px;
    margin-top: 17px;
}

.kpi-foot {
    color: #91a2ba;
    font-size: 11px;
    margin-top: 5px;
}

.blue {
    --accent: #38bdf8;
    --glow: rgba(56,189,248,0.13);
}

.red {
    --accent: #fb7185;
    --glow: rgba(251,113,133,0.13);
}

.green {
    --accent: #34d399;
    --glow: rgba(52,211,153,0.13);
}

.purple {
    --accent: #a78bfa;
    --glow: rgba(167,139,250,0.15);
}

.panel {
    background: linear-gradient(145deg, #111c2e, #0b1321);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 18px;
}

.insight-card {
    background: linear-gradient(120deg, #171331, #0e192d);
    border: 1px solid #514080;
    border-radius: 17px;
    padding: 22px;
    margin: 20px 0;
    box-shadow: inset 0 0 30px rgba(167,139,250,0.07);
}

.insight-heading {
    color: #d8c8ff;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 12px;
}

.insight-text {
    color: #b9c7dc;
    font-size: 13px;
    line-height: 1.8;
}

.sidebar-brand {
    text-align: center;
    padding: 20px 5px 25px;
}

.sidebar-symbol {
    color: var(--blue);
    font-size: 45px;
    text-shadow: 0 0 25px #087cff;
}

.sidebar-name {
    color: white;
    font-size: 23px;
    font-weight: 900;
    letter-spacing: 3px;
}

.sidebar-caption {
    color: #8296b6;
    font-size: 9px;
    letter-spacing: 2px;
    margin-top: 5px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #087dff, #7049e8);
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 700;
    padding: 8px 17px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    box-shadow: 0 0 22px rgba(50,120,255,0.4);
    color: white;
    border: 0;
}

[data-testid="stMetric"] {
    background: #111c2e;
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 15px;
}

[data-testid="stMetricValue"] {
    color: white;
}

hr {
    border-color: var(--border);
}

@keyframes rise {
    from { opacity: 0; transform: translateY(15px); }
    to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 850px) {
    .kpi-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 500px) {
    .kpi-grid {
        grid-template-columns: 1fr;
    }
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# REUSABLE COMPONENTS
# =========================================================

def show_kpis(cards):

    html = '<div class="kpi-grid">'

    for icon, label, value, foot, color in cards:
        html += f"""
        <div class="kpi-card {color}">
            <div class="kpi-top">
                <span class="kpi-icon">{icon}</span>
                <span class="kpi-label">{label}</span>
            </div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-foot">{foot}</div>
        </div>
        """

    html += "</div>"
    st.html(html)


def section(title, caption=None):

    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )

    if caption:
        st.markdown(
            f'<div class="section-caption">{caption}</div>',
            unsafe_allow_html=True
        )


def style_chart(fig, height=350):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#b8c8df",
            size=12
        ),
        margin=dict(l=15, r=15, t=55, b=15),
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        ),
        hoverlabel=dict(
            bgcolor="#142239",
            font_color="white"
        )
    )

    fig.update_xaxes(
        gridcolor="#1d2b43",
        zerolinecolor="#1d2b43"
    )

    fig.update_yaxes(
        gridcolor="#1d2b43",
        zerolinecolor="#1d2b43"
    )

    return fig


def insight(title, message):

    st.html(f"""
    <div class="insight-card">
        <div class="insight-heading">✦ &nbsp; {title}</div>
        <div class="insight-text">{message}</div>
    </div>
    """)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.html("""
    <div class="sidebar-brand">
        <div class="sidebar-symbol">◈</div>
        <div class="sidebar-name">FORESIGHT</div>
        <div class="sidebar-caption">INTELLIGENCE PLATFORM</div>
    </div>
    """)

    st.markdown("---")
    st.caption("MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Inventory Intelligence",
            "Demand Forecast",
            "Model Performance"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.caption("PROJECT INFORMATION")
    st.markdown("**FORESIGHT INTELLIGENCE**")
    st.caption("Demand & Inventory Intelligence")
    st.caption("Version 1.0")

    st.markdown("---")
    st.caption("SYSTEM STATUS")
    st.success("Dashboard active")

# =========================================================
# PAGE HEADER
# =========================================================

page_info = {
    "Overview": (
        "Command Center",
        "Your demand and inventory intelligence at a glance."
    ),
    "Inventory Intelligence": (
        "Inventory Intelligence",
        "Monitor stock exposure and identify products requiring attention."
    ),
    "Demand Forecast": (
        "Demand Forecast",
        "Explore predicted demand across the forecast period."
    ),
    "Model Performance": (
        "Model Performance",
        "Evaluate and compare machine learning model performance."
    )
}

heading, subtitle = page_info[page]

st.markdown(
    '<div class="live-status">● &nbsp; SYSTEM ACTIVE &nbsp; · &nbsp; FORESIGHT</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="brand">FORESIGHT INTELLIGENCE PLATFORM</div>'
    f'<div class="hero-title">{heading}</div>'
    f'<div class="hero-subtitle">{subtitle}</div>',
    unsafe_allow_html=True
)

# =========================================================
# OVERVIEW PAGE
# =========================================================

if page == "Overview":

    show_kpis([
        ("▦", "TOTAL PRODUCTS", f"{forecast["SKU"].nunique():,}", "Products monitored", "blue"),
        ("▲", "HIGH RISK", f"{high_count:,}", "Require inventory review", "red"),
        ("✓", "LOW RISK", f"{low_count:,}", "Classified low risk", "green"),
        ("▥", "FORECAST DEMAND", f"{forecast[forecast_col].sum():,.0f}", "Predicted units", "purple")
    ])

    left, right = st.columns([1.55, 1])

    with left:

        section("▥  Demand Overview", "Daily projected demand across all products")

        if (
            not forecast.empty
            and forecast_col
            and "Date" in forecast.columns
        ):

            daily = (
                forecast.groupby("Date")[forecast_col]
                .sum()
                .reset_index()
            )

            fig = px.area(
                daily,
                x="Date",
                y=forecast_col,
                title="Projected Daily Demand"
            )

            fig.update_traces(
                line=dict(color="#38bdf8", width=3),
                fillcolor="rgba(56,189,248,0.15)"
            )

            st.plotly_chart(
                style_chart(fig, 350),
                width="stretch"
            )

        else:
            st.info("Forecast data is unavailable.")

    with right:

        section("⬡  Inventory Risk", "Product risk classification")

        if high_count + low_count > 0:

            risk_data = pd.DataFrame({
                "Risk": ["High Risk", "Low Risk"],
                "Products": [high_count, low_count]
            })

            fig = px.pie(
                risk_data,
                names="Risk",
                values="Products",
                hole=0.68,
                color="Risk",
                color_discrete_map={
                    "High Risk": "#fb7185",
                    "Low Risk": "#34d399"
                }
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent"
            )

            st.plotly_chart(
                style_chart(fig, 350),
                width="stretch"
            )

        else:
            st.info("Inventory risk data is unavailable.")

    section("⚠  Products Requiring Attention")

    if not high_items.empty:
        st.dataframe(
            high_items,
            width="stretch",
            hide_index=True
        )
    else:
        st.success("No high-risk products found.")

    insight(
        "FORESIGHT INTELLIGENCE",
        "Use the Inventory Intelligence section to investigate products "
        "with elevated stock risk. Use Demand Forecast to explore predicted "
        "sales and support inventory planning."
    )

# =========================================================
# INVENTORY INTELLIGENCE PAGE
# =========================================================

elif page == "Inventory Intelligence":

    show_kpis([
        ("▦", "TOTAL PRODUCTS", f"{total_skus:,}", "Products monitored", "blue"),
        ("▲", "HIGH RISK", f"{high_count:,}", "Require attention", "red"),
        ("✓", "LOW RISK", f"{low_count:,}", "Low-risk products", "green"),
        ("◈", "RISK RATE", f"{risk_rate:.1f}%", "High-risk share", "purple")
    ])

    section("Inventory Risk Distribution")

    if not risk.empty and "Inventory_Risk" in risk.columns:

        counts = (
            risk["Inventory_Risk"]
            .value_counts()
            .rename_axis("Risk Category")
            .reset_index(name="Products")
        )

        fig = px.bar(
            counts,
            x="Risk Category",
            y="Products",
            color="Risk Category",
            text="Products",
            color_discrete_map={
                "High Risk": "#fb7185",
                "Low Risk": "#34d399"
            }
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            style_chart(fig, 350),
            width="stretch"
        )

    else:
        st.info("Inventory risk data is unavailable.")

    section("High Risk Products", "Products that may require inventory review")

    if not high_items.empty:

        st.dataframe(
            high_items,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "↓ Download High Risk Report",
            data=high_items.to_csv(index=False).encode("utf-8"),
            file_name="high_risk_inventory_report.csv",
            mime="text/csv"
        )

    else:
        st.success("No high-risk products found.")


    section("Replenishment Recommendations",
            "Suggested actions to improve inventory availability")

    recommendation_path = REPORTS_DIR / "inventory_recommendations.csv"

    if recommendation_path.exists():
        recommendations = pd.read_csv(recommendation_path)

        if not recommendations.empty:
            display_columns = [
                "SKU", "Inventory_Risk", "Urgency",
                "Current_Stock", "On_Order",
                "Recommended_Order_Qty", "Recommended_Action"
            ]

            available_columns = [
                col for col in display_columns
                if col in recommendations.columns
            ]

            st.dataframe(
                recommendations[available_columns],
                width="stretch",
                hide_index=True
            )

            st.download_button(
                "↓ Download Replenishment Recommendations",
                data=recommendations.to_csv(index=False).encode("utf-8"),
                file_name="inventory_recommendations.csv",
                mime="text/csv"
            )
        else:
            st.info("No replenishment recommendations available.")
    else:
        st.warning("Generate the inventory recommendation report first.")

    section("Complete Inventory Report")

    if not risk.empty:
        st.dataframe(
            risk,
            width="stretch",
            hide_index=True
        )
    else:
        st.warning("Inventory report is unavailable.")

# =========================================================
# DEMAND FORECAST PAGE
# =========================================================

elif page == "Demand Forecast":

    forecast = forecast.copy()

    if "Date" in forecast.columns:
        forecast["Date"] = pd.to_datetime(
            forecast["Date"], errors="coerce"
        )
        forecast = forecast.dropna(subset=["Date"])

    st.markdown("### Forecast Filters")
    filter_col1, filter_col2 = st.columns(2)

    if "SKU" in forecast.columns:
        sku_options = ["All SKUs"] + sorted(
            forecast["SKU"].dropna().unique().tolist()
        )
        selected_filter_sku = filter_col1.selectbox(
            "Filter by Product",
            sku_options
        )
        if selected_filter_sku != "All SKUs":
            forecast = forecast[
                forecast["SKU"] == selected_filter_sku
            ]

    if "Date" in forecast.columns and not forecast.empty:
        min_date = forecast["Date"].min().date()
        max_date = forecast["Date"].max().date()

        selected_dates = filter_col2.date_input(
            "Select Forecast Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )

        if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
            start_date, end_date = selected_dates
            forecast = forecast[
                forecast["Date"].dt.date.between(start_date, end_date)
            ]

    show_kpis([
        ("◷", "FORECAST PERIOD", "30 DAYS", "Forecast window", "blue"),
        ("▥", "TOTAL DEMAND", f"{forecast_total:,.0f}", "Predicted units", "purple"),
        ("▦", "PRODUCTS", f"{total_skus:,}", "Products monitored", "green"),
        ("⌁", "PREDICTIONS", f"{len(forecast):,}", "Forecast records", "red")
    ])

    if not forecast.empty and forecast_col:

        if "Date" in forecast.columns:

            section("30-Day Demand Projection")

            daily = (
                forecast.groupby("Date")[forecast_col]
                .sum()
                .reset_index()
            )

            fig = px.line(
                daily,
                x="Date",
                y=forecast_col,
                markers=True,
                title="Total Forecast Demand"
            )

            fig.update_traces(
                line=dict(color="#38bdf8", width=3),
                marker=dict(size=7)
            )

            st.plotly_chart(
                style_chart(fig, 400),
                width="stretch"
            )

        if "SKU" in forecast.columns:

            section("Individual Product Forecast")

            sku_list = sorted(
                forecast["SKU"].dropna().unique().tolist()
            )

            if sku_list:

                selected_sku = st.selectbox(
                    "Select Product SKU",
                    sku_list
                )

                sku_data = forecast[
                    forecast["SKU"] == selected_sku
                ].copy()

                if "Date" in sku_data.columns:

                    fig = px.area(
                        sku_data,
                        x="Date",
                        y=forecast_col,
                        title=f"Demand Projection — {selected_sku}"
                    )

                    fig.update_traces(
                        line=dict(color="#a78bfa", width=3),
                        fillcolor="rgba(167,139,250,0.13)"
                    )

                    st.plotly_chart(
                        style_chart(fig, 350),
                        width="stretch"
                    )

                st.metric(
                    "Predicted Product Demand",
                    f"{sku_data[forecast_col].sum():,.0f} units"
                )

        section("Forecast Records")

        st.dataframe(
            forecast,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "↓ Download Forecast Report",
            data=forecast.to_csv(index=False).encode("utf-8"),
            file_name="future_sales_forecast.csv",
            mime="text/csv"
        )

    else:
        st.warning("Forecast data or prediction column is unavailable.")

# =========================================================
# MODEL PERFORMANCE PAGE
# =========================================================

elif page == "Model Performance":

    section("Model Evaluation Metrics")

    if not metrics.empty:

        st.dataframe(
            metrics,
            width="stretch",
            hide_index=True
        )

        metric_cols = st.columns(3)

        for i, metric in enumerate(["MAE", "RMSE", "WAPE (%)"]):

            if metric in metrics.columns:

                with metric_cols[i]:

                    st.metric(
                        metric,
                        f"{metrics[metric].iloc[-1]:,.2f}"
                    )

        section("Model Comparison")

        available_metrics = [
            col for col in ["MAE", "RMSE", "WAPE (%)"]
            if col in metrics.columns
        ]

        if available_metrics:

            fig = px.bar(
                metrics,
                x="Model",
                y=available_metrics,
                barmode="group",
                title="Baseline vs XGBoost Performance",
                color_discrete_sequence=[
                    "#38bdf8",
                    "#a78bfa",
                    "#34d399"
                ]
            )

            st.plotly_chart(
                style_chart(fig, 400),
                width="stretch"
            )

    else:
        st.warning("Model metrics file is unavailable.")

    insight(
        "FORECASTING ENGINE",
        "XGBoost Regressor uses historical sales, lag features, rolling "
        "averages, promotions and calendar information to generate "
        "demand predictions."
    )

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div style="
    text-align:center;
    padding:22px 10px;
    color:#71839e;
    font-size:10px;
    font-weight:700;
    letter-spacing:2px;
">
    ◈ FORESIGHT INTELLIGENCE PLATFORM
    <br><br>
    DEMAND FORECASTING &nbsp; · &nbsp;
    INVENTORY ANALYTICS &nbsp; · &nbsp;
    MACHINE LEARNING
    <br><br>
    PROJECT FORESIGHT | VERSION 1.0
</div>
""", unsafe_allow_html=True)



# =====================================================
