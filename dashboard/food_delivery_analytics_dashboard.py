
# ================================================================
# PROJECT: ZOMATO FOOD DELIVERY ANALYTICS
# FILE: dashboard/app.py
# Interactive Business Intelligence Dashboard
# ================================================================

from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


# ================================================================
# 1. PAGE CONFIGURATION
# ================================================================

st.set_page_config(
    page_title="Zomato Food Delivery Analytics",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ================================================================
# 2. DASHBOARD STYLING
# ================================================================

st.markdown("""
<style>

.stApp {
    background-color: #F1F3F7;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
}

h1 {
    color: #172538 !important;
    font-weight: 850 !important;
    letter-spacing: -0.8px;
}

h2 {
    color: #172538 !important;
    font-weight: 800 !important;
    font-size: 1.55rem !important;
    border-bottom: 3px solid #E23744;
    padding-bottom: 10px;
}

h3 {
    color: #26374A !important;
    font-weight: 750 !important;
}

h4 {
    color: #172538 !important;
    font-size: 1.25rem !important;
    font-weight: 800 !important;
    letter-spacing: 0.2px;
    margin-top: 15px;
    margin-bottom: 12px;
}

p, label {
    color: #344054;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #D8DEE8;
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 2px 7px rgba(20, 35, 55, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #526174 !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
}

[data-testid="stMetricValue"] {
    color: #172538 !important;
    font-weight: 800 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #202C3B;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #172538;
}

[data-testid="stSidebar"] input {
    color: #172538 !important;
}

/* Slider endpoint values */
[data-testid="stSlider"] [data-testid="stTickBarMin"],
[data-testid="stSlider"] [data-testid="stTickBarMax"],
[data-testid="stSlider"] [data-testid="stTickBarMin"] div,
[data-testid="stSlider"] [data-testid="stTickBarMax"] div {
    color: #172538 !important;
    font-size: 16px !important;
    font-weight: 900 !important;
    -webkit-text-stroke: 0.4px #172538;
    text-shadow: 0.3px 0 #172538;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    border-bottom: 2px solid #D7DDE6;
}

.stTabs [data-baseweb="tab"] {
    background-color: #E3E8EF;
    border-radius: 8px 8px 0 0;
    padding: 10px 16px;
}

.stTabs [aria-selected="true"] {
    background-color: #E23744 !important;
    color: #FFFFFF !important;
}

.stTabs [aria-selected="false"] {
    color: #26374A !important;
    font-weight: 650;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #D8DEE8;
    border-radius: 10px;
}

/* Buttons */
.stButton button {
    background-color: #E23744;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: 650;
}

.stButton button:hover {
    background-color: #BE2633;
    color: white;
}

hr {
    border-color: #D8DEE8;
}

</style>
""", unsafe_allow_html=True)


# ================================================================
# 3. PROJECT PATH AND DATA LOADING
# ================================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FEATURED_PATH = PROJECT_ROOT / "data" / "processed" / "zomato_featured.csv"
CLEAN_PATH = PROJECT_ROOT / "data" / "processed" / "zomato_clean.csv"


@st.cache_data
def load_data():

    if FEATURED_PATH.exists():
        file_path = FEATURED_PATH

    elif CLEAN_PATH.exists():
        file_path = CLEAN_PATH

    else:
        raise FileNotFoundError(
            "Processed dataset not found. "
            "Please check data/processed/."
        )

    data = pd.read_csv(file_path)
    data.columns = data.columns.str.strip()

    # Convert columns that are mostly numeric.
    for column in data.columns:

        if data[column].dtype == "object":

            converted = pd.to_numeric(
                data[column],
                errors="coerce"
            )

            if (
                converted.notna().sum() > 0
                and converted.notna().sum()
                >= data[column].notna().sum() * 0.8
            ):
                data[column] = converted

    numerical_columns = [
        "Time_taken_min",
        "Distance_km",
        "Order_Hour",
        "Order_Day_Number",
        "Order_Month",
        "multiple_deliveries",
        "Vehicle_condition",
        "Delivery_person_Age",
        "Delivery_person_Ratings"
    ]

    for column in numerical_columns:

        if column in data.columns:
            data[column] = pd.to_numeric(
                data[column],
                errors="coerce"
            )

    if "Time_taken_min" in data.columns:
        data = data.dropna(subset=["Time_taken_min"])

    return data


try:
    df = load_data()

except Exception as error:

    st.error(f"Unable to load the dataset: {error}")

    st.info(
        "Check that zomato_featured.csv or zomato_clean.csv "
        "exists inside data/processed."
    )

    st.stop()


# ================================================================
# 4. COLUMN VALIDATION
# ================================================================

if "Time_taken_min" not in df.columns:

    st.error(
        "The dataset does not contain the required "
        "'Time_taken_min' column."
    )

    st.stop()


def has_column(column):
    return column in df.columns


def available_columns(columns):
    return [column for column in columns if column in df.columns]


# ================================================================
# 5. HELPER FUNCTIONS
# ================================================================

CHART_TEMPLATE = "plotly_white"

CHART_COLORS = [
    "#E23744",
    "#26374A",
    "#F4A261",
    "#2A9D8F",
    "#457B9D",
    "#9B5DE5",
    "#F15BB5",
    "#8D99AE"
]


def section_header(title, description=None):

    with st.container(border=True):

        st.subheader(title)

        if description:
            st.caption(description)


def style_chart(fig, height=430):

    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial, sans-serif",
            size=16,
            color="#172538"
        ),

        title=dict(
            font=dict(
                family="Arial, sans-serif",
                size=23,
                color="#172538"
            ),
            x=0.02,
            xanchor="left"
        ),

        legend=dict(
            font=dict(
                family="Arial, sans-serif",
                size=15,
                color="#172538"
            ),
            title_font=dict(
                family="Arial, sans-serif",
                size=16,
                color="#172538"
            ),
            bgcolor="#FFFFFF"
        ),

        margin=dict(
            l=85,
            r=50,
            t=85,
            b=85
        ),

        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#CBD2DC",
            font=dict(
                family="Arial, sans-serif",
                size=15,
                color="#172538"
            )
        )
    )

    axis_settings = dict(
        showgrid=True,
        gridcolor="#E5E9EF",
        zeroline=False,
        showline=True,
        linecolor="#8792A2",
        linewidth=1,
        ticks="outside",
        tickcolor="#687586",
        tickwidth=1,
        ticklen=6,
        tickfont=dict(
            family="Arial, sans-serif",
            size=15,
            color="#26374A"
        ),
        title_font=dict(
            family="Arial, sans-serif",
            size=18,
            color="#172538"
        ),
        automargin=True
    )

    fig.update_xaxes(**axis_settings)
    fig.update_yaxes(**axis_settings)

    return fig


def show_chart(fig, key=None):

    fig = style_chart(fig)

    st.plotly_chart(
        fig,
        use_container_width=True,
        key=key
    )


# ================================================================
# WEEKDAY ORDERING HELPER
# ================================================================

WEEKDAY_ORDER = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def prepare_day_data(data):

    if has_column("Order_Day"):

        day_data = data[["Order_Day"]].copy()

        day_data["Order_Day"] = (
            day_data["Order_Day"]
            .astype("string")
            .str.strip()
        )

        day_data = day_data.dropna(subset=["Order_Day"])

        if not day_data.empty:

            day_counts = (
                day_data.groupby("Order_Day")
                .size()
                .reset_index(name="Orders")
            )

            day_counts["Order_Day"] = (
                day_counts["Order_Day"].str.title()
            )

            day_counts = (
                day_counts.groupby("Order_Day")["Orders"]
                .sum()
                .reset_index()
            )

            if set(day_counts["Order_Day"]).issubset(
                set(WEEKDAY_ORDER)
            ):

                day_counts["Order_Day"] = pd.Categorical(
                    day_counts["Order_Day"],
                    categories=WEEKDAY_ORDER,
                    ordered=True
                )

                day_counts = day_counts.sort_values("Order_Day")

            else:

                day_counts = day_counts.sort_values(
                    "Orders",
                    ascending=False
                )

            return day_counts

    if has_column("Order_Day_Number"):

        day_data = data.copy()

        day_data["Order_Day_Number"] = pd.to_numeric(
            day_data["Order_Day_Number"],
            errors="coerce"
        )

        day_data = day_data.dropna(
            subset=["Order_Day_Number"]
        )

        if not day_data.empty:

            day_counts = (
                day_data.groupby("Order_Day_Number")
                .size()
                .reset_index(name="Orders")
            )

            day_counts["Order_Day"] = (
                day_counts["Order_Day_Number"].map({
                    0: "Monday",
                    1: "Tuesday",
                    2: "Wednesday",
                    3: "Thursday",
                    4: "Friday",
                    5: "Saturday",
                    6: "Sunday"
                })
            )

            if day_counts["Order_Day"].notna().all():

                return day_counts.sort_values(
                    "Order_Day_Number"
                )

            return day_counts.sort_values("Order_Day_Number")

    return pd.DataFrame()


# ================================================================
# 6. SIDEBAR FILTERS
# ================================================================

def get_filtered_data(data):

    filtered = data.copy()

    with st.sidebar:

        st.markdown("---")
        st.subheader("🔎 Dashboard Filters")

        st.caption(
            "Select filters to explore the delivery data."
        )

        if has_column("City"):

            cities = sorted(
                filtered["City"].dropna().astype(str).unique()
            )

            selected_cities = st.multiselect(
                "City",
                cities,
                default=cities,
                key="filter_city"
            )

            filtered = filtered[
                filtered["City"].astype(str).isin(selected_cities)
            ]

        if has_column("Weather_conditions"):

            weather_values = sorted(
                filtered["Weather_conditions"]
                .dropna()
                .astype(str)
                .unique()
            )

            selected_weather = st.multiselect(
                "Weather Conditions",
                weather_values,
                default=weather_values,
                key="filter_weather"
            )

            filtered = filtered[
                filtered["Weather_conditions"]
                .astype(str)
                .isin(selected_weather)
            ]

        if has_column("Road_traffic_density"):

            traffic_values = sorted(
                filtered["Road_traffic_density"]
                .dropna()
                .astype(str)
                .unique()
            )

            selected_traffic = st.multiselect(
                "Road Traffic Density",
                traffic_values,
                default=traffic_values,
                key="filter_traffic"
            )

            filtered = filtered[
                filtered["Road_traffic_density"]
                .astype(str)
                .isin(selected_traffic)
            ]

        if has_column("Type_of_vehicle"):

            vehicle_values = sorted(
                filtered["Type_of_vehicle"]
                .dropna()
                .astype(str)
                .unique()
            )

            selected_vehicles = st.multiselect(
                "Vehicle Type",
                vehicle_values,
                default=vehicle_values,
                key="filter_vehicle"
            )

            filtered = filtered[
                filtered["Type_of_vehicle"]
                .astype(str)
                .isin(selected_vehicles)
            ]

        min_time = float(filtered["Time_taken_min"].min())
        max_time = float(filtered["Time_taken_min"].max())

        if min_time < max_time:

            selected_time = st.slider(
                "Delivery Time (minutes)",
                min_value=min_time,
                max_value=max_time,
                value=(min_time, max_time),
                key="filter_delivery_time"
            )

            filtered = filtered[
                filtered["Time_taken_min"].between(
                    selected_time[0],
                    selected_time[1]
                )
            ]

        if has_column("Distance_km"):

            distance_data = filtered["Distance_km"].dropna()

            if not distance_data.empty:

                min_distance = float(distance_data.min())
                max_distance = float(distance_data.max())

                if min_distance < max_distance:

                    selected_distance = st.slider(
                        "Delivery Distance (km)",
                        min_value=min_distance,
                        max_value=max_distance,
                        value=(min_distance, max_distance),
                        key="filter_distance"
                    )

                    filtered = filtered[
                        filtered["Distance_km"].between(
                            selected_distance[0],
                            selected_distance[1]
                        )
                    ]

        if has_column("Order_Hour"):

            hours = filtered["Order_Hour"].dropna()

            if not hours.empty:

                min_hour = int(hours.min())
                max_hour = int(hours.max())

                if min_hour < max_hour:

                    selected_hours = st.slider(
                        "Order Hour",
                        min_value=min_hour,
                        max_value=max_hour,
                        value=(min_hour, max_hour),
                        key="filter_hour"
                    )

                    filtered = filtered[
                        filtered["Order_Hour"].between(
                            selected_hours[0],
                            selected_hours[1]
                        )
                    ]

        st.markdown("---")

        st.caption(
            f"Showing {len(filtered):,} filtered orders"
        )

        if st.button("Reset Dashboard Filters"):

            st.session_state.clear()
            st.rerun()

    return filtered


# ================================================================
# 7. SIDEBAR INTRODUCTION AND FILTERS
# ================================================================

with st.sidebar:

    st.title("🍔 Zomato Analytics")

    st.write(
        "Explore food delivery performance "
        "through interactive business intelligence."
    )

    st.markdown("---")
    st.markdown("### 📊 Dashboard Information")

    st.write(f"Dataset Records: {len(df):,}")
    st.write(f"Available Features: {len(df.columns)}")
    st.write("Data Source: Processed Zomato Dataset")


filtered_df = get_filtered_data(df)


# ================================================================
# 8. MAIN DASHBOARD HEADER
# ================================================================

with st.container(border=True):

    st.title("🍔 Zomato Food Delivery Analytics")

    st.markdown(
        "**Interactive Business Intelligence Dashboard**"
    )

    st.write(
        "Explore food delivery performance, order distribution, "
        "traffic conditions, weather, delivery distance and "
        "operational efficiency."
    )

    st.caption(
        "DATA ANALYTICS  •  BUSINESS INTELLIGENCE  •  DATA VISUALIZATION"
    )

st.write("")


# ================================================================
# 9. KPI CALCULATIONS
# ================================================================

total_orders = len(filtered_df)

average_delivery = (
    filtered_df["Time_taken_min"].mean()
    if total_orders else 0
)

median_delivery = (
    filtered_df["Time_taken_min"].median()
    if total_orders else 0
)

longest_delivery = (
    filtered_df["Time_taken_min"].max()
    if total_orders else 0
)

average_distance = (
    filtered_df["Distance_km"].mean()
    if has_column("Distance_km") and total_orders
    else 0
)

average_rating = (
    filtered_df["Delivery_person_Ratings"].mean()
    if has_column("Delivery_person_Ratings") and total_orders
    else None
)


# ================================================================
# 10. KPI CARDS
# ================================================================

section_header(
    "📌 Key Performance Indicators",
    "Important delivery performance metrics based on the selected filters."
)

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Total Orders", f"{total_orders:,}")
k2.metric("Delivery Turnaround", f"{average_delivery:.1f} min")
k3.metric("Typical Delivery Time", f"{median_delivery:.1f} min")
k4.metric("Route Distance", f"{average_distance:.2f} km")
k5.metric(
    "Delivery Partner Rating",
    f"{average_rating:.2f}" if average_rating is not None else "N/A"
)

if total_orders == 0:

    st.warning(
        "No orders match the selected filters. "
        "Please change your filters."
    )

    st.stop()

st.write("")


# ================================================================
# 11. DASHBOARD TABS
# ================================================================

tabs = st.tabs([
    "📊 Overview",
    "📦 Order Distribution",
    "🚦 Traffic & Weather",
    "📍 Distance Analysis",
    "⏰ Time Analysis",
    "⚙️ Operations",
    "🛵 Rider Analysis",
    "🔗 Combined Analysis",
    "💡 Business Insights",
    "📋 Data Explorer"
])


# ================================================================
# TAB 1: OVERVIEW
# ================================================================

with tabs[0]:

    section_header(
        "Delivery Performance Overview",
        "Understand overall delivery time patterns and delivery performance."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Delivery Time Distribution")

        fig = px.histogram(
            filtered_df,
            x="Time_taken_min",
            nbins=30,
            color_discrete_sequence=["#E23744"],
            labels={
                "Time_taken_min": "Delivery Time (minutes)",
                "count": "Number of Orders"
            }
        )

        show_chart(fig, "overview_histogram")

    with col2:

        st.markdown("#### Delivery Time Box Plot")

        fig = px.box(
            filtered_df,
            y="Time_taken_min",
            color_discrete_sequence=["#457B9D"],
            points="outliers",
            labels={
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "overview_boxplot")

    if has_column("City"):

        st.markdown("#### Delivery Time by City")

        city_data = (
            filtered_df.groupby("City")["Time_taken_min"]
            .mean()
            .reset_index()
            .sort_values("Time_taken_min", ascending=False)
        )

        fig = px.bar(
            city_data,
            x="City",
            y="Time_taken_min",
            color="Time_taken_min",
            color_continuous_scale="Reds",
            labels={
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "overview_city")

    if has_column("Order_Hour"):

        st.markdown("#### Orders by Hour")

        hourly = (
            filtered_df.groupby("Order_Hour")
            .size()
            .reset_index(name="Orders")
            .sort_values("Order_Hour")
        )

        fig = px.line(
            hourly,
            x="Order_Hour",
            y="Orders",
            markers=True,
            color_discrete_sequence=["#E23744"],
            labels={
                "Order_Hour": "Order Hour",
                "Orders": "Number of Orders"
            }
        )

        show_chart(fig, "overview_hourly")


# ================================================================
# TAB 2: ORDER DISTRIBUTION
# ================================================================

with tabs[1]:

    section_header(
        "Order Distribution Analysis",
        "Explore order patterns across cities, order categories and festivals."
    )

    col1, col2 = st.columns(2)

    if has_column("City"):

        with col1:

            st.markdown("#### Orders by City")

            city_counts = (
                filtered_df["City"]
                .value_counts()
                .reset_index()
            )

            city_counts.columns = ["City", "Orders"]

            fig = px.bar(
                city_counts,
                x="City",
                y="Orders",
                color="Orders",
                color_continuous_scale="Reds"
            )

            show_chart(fig, "orders_city")

        with col2:

            st.markdown("#### City Order Share")

            fig = px.pie(
                city_counts,
                names="City",
                values="Orders",
                hole=0.5,
                color_discrete_sequence=CHART_COLORS
            )

            show_chart(fig, "orders_city_pie")

    if has_column("Type_of_order"):

        st.markdown("#### Orders by Order Type")

        order_type = (
            filtered_df["Type_of_order"]
            .value_counts()
            .reset_index()
        )

        order_type.columns = ["Order Type", "Orders"]

        fig = px.bar(
            order_type,
            x="Order Type",
            y="Orders",
            color="Order Type",
            color_discrete_sequence=CHART_COLORS
        )

        show_chart(fig, "orders_type")

    if has_column("Festival"):

        st.markdown("#### Festival vs Non-Festival Orders")

        festival_data = (
            filtered_df["Festival"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        festival_data.columns = ["Festival", "Orders"]

        fig = px.pie(
            festival_data,
            names="Festival",
            values="Orders",
            hole=0.45,
            color_discrete_sequence=CHART_COLORS
        )

        show_chart(fig, "orders_festival")


# ================================================================
# TAB 3: TRAFFIC AND WEATHER
# ================================================================

with tabs[2]:

    section_header(
        "Traffic and Weather Analysis",
        "Investigate how road traffic and weather conditions relate to delivery time."
    )

    col1, col2 = st.columns(2)

    if has_column("Road_traffic_density"):

        with col1:

            st.markdown("#### Orders by Traffic Density")

            traffic = (
                filtered_df["Road_traffic_density"]
                .value_counts()
                .reset_index()
            )

            traffic.columns = ["Traffic", "Orders"]

            fig = px.pie(
                traffic,
                names="Traffic",
                values="Orders",
                hole=0.45,
                color_discrete_sequence=CHART_COLORS
            )

            show_chart(fig, "traffic_distribution")

        with col2:

            st.markdown("#### Delivery Time by Traffic")

            traffic_time = (
                filtered_df.groupby("Road_traffic_density")
                ["Time_taken_min"]
                .mean()
                .reset_index()
                .sort_values("Time_taken_min", ascending=False)
            )

            fig = px.bar(
                traffic_time,
                x="Road_traffic_density",
                y="Time_taken_min",
                color="Time_taken_min",
                color_continuous_scale="Reds",
                labels={
                    "Road_traffic_density": "Traffic Density",
                    "Time_taken_min": "Delivery Time (minutes)"
                }
            )

            show_chart(fig, "traffic_delivery")

    if has_column("Weather_conditions"):

        st.markdown("#### Delivery Time by Weather")

        weather_time = (
            filtered_df.groupby("Weather_conditions")
            ["Time_taken_min"]
            .mean()
            .reset_index()
            .sort_values("Time_taken_min", ascending=False)
        )

        fig = px.bar(
            weather_time,
            x="Weather_conditions",
            y="Time_taken_min",
            color="Time_taken_min",
            color_continuous_scale="Blues",
            labels={
                "Weather_conditions": "Weather",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "weather_delivery")

    if (
        has_column("Weather_conditions")
        and has_column("Road_traffic_density")
    ):

        st.markdown("#### Traffic and Weather Order Distribution")

        combined = pd.crosstab(
            filtered_df["Weather_conditions"],
            filtered_df["Road_traffic_density"]
        )

        fig = px.imshow(
            combined,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="Reds",
            labels={
                "x": "Traffic Density",
                "y": "Weather",
                "color": "Orders"
            }
        )

        show_chart(fig, "traffic_weather_heatmap")


# ================================================================
# TAB 4: DISTANCE ANALYSIS
# ================================================================

with tabs[3]:

    section_header(
        "Delivery Distance Analysis",
        "Explore the relationship between delivery distance and delivery time."
    )

    if has_column("Distance_km"):

        distance_data = filtered_df.dropna(
            subset=["Distance_km", "Time_taken_min"]
        )

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("#### Distance Distribution")

            fig = px.histogram(
                distance_data,
                x="Distance_km",
                nbins=30,
                color_discrete_sequence=["#457B9D"],
                labels={
                    "Distance_km": "Distance (km)"
                }
            )

            show_chart(fig, "distance_histogram")

        with col2:

            st.markdown("#### Distance vs Delivery Time")

            fig = px.scatter(
                distance_data,
                x="Distance_km",
                y="Time_taken_min",
                color=(
                    "Road_traffic_density"
                    if has_column("Road_traffic_density")
                    else None
                ),
                opacity=0.6,
                labels={
                    "Distance_km": "Distance (km)",
                    "Time_taken_min": "Delivery Time (minutes)"
                }
            )

            show_chart(fig, "distance_scatter")

        st.markdown("#### Delivery Time by Distance Group")

        distance_data = distance_data.copy()

        distance_data["Distance_Group"] = pd.cut(
            distance_data["Distance_km"],
            bins=[-np.inf, 2, 5, 8, 12, np.inf],
            labels=[
                "0–2 km",
                "2–5 km",
                "5–8 km",
                "8–12 km",
                "Above 12 km"
            ]
        )

        distance_groups = (
            distance_data.groupby(
                "Distance_Group",
                observed=False
            )["Time_taken_min"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            distance_groups,
            x="Distance_Group",
            y="Time_taken_min",
            color="Time_taken_min",
            color_continuous_scale="Reds",
            labels={
                "Distance_Group": "Distance Group",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "distance_groups")

    else:

        st.info("Distance_km is not available in this dataset.")


# ================================================================
# TAB 5: TIME ANALYSIS
# ================================================================

with tabs[4]:

    section_header(
        "Order Time Analysis",
        "Identify busy order periods and delivery time patterns."
    )

    if has_column("Order_Hour"):

        hourly_orders = (
            filtered_df.groupby("Order_Hour")
            .size()
            .reset_index(name="Orders")
            .sort_values("Order_Hour")
        )

        st.markdown("#### Hourly Order Trend")

        fig = px.line(
            hourly_orders,
            x="Order_Hour",
            y="Orders",
            markers=True,
            line_shape="spline",
            color_discrete_sequence=["#E23744"],
            labels={
                "Order_Hour": "Order Hour",
                "Orders": "Number of Orders"
            }
        )

        show_chart(fig, "time_hourly_orders")

        st.markdown("#### Delivery Time by Order Hour")

        hourly_delivery = (
            filtered_df.groupby("Order_Hour")
            ["Time_taken_min"]
            .mean()
            .reset_index()
            .sort_values("Order_Hour")
        )

        fig = px.area(
            hourly_delivery,
            x="Order_Hour",
            y="Time_taken_min",
            color_discrete_sequence=["#457B9D"],
            labels={
                "Order_Hour": "Order Hour",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "time_hourly_delivery")

    day_orders = prepare_day_data(filtered_df)

    st.markdown("#### Orders by Day")

    if not day_orders.empty:

        day_column = (
            "Order_Day"
            if "Order_Day" in day_orders.columns
            else "Order_Day_Number"
        )

        fig = px.bar(
            day_orders,
            x=day_column,
            y="Orders",
            color="Orders",
            color_continuous_scale="Blues",
            labels={
                day_column: "Day of Week",
                "Orders": "Number of Orders"
            }
        )

        fig.update_layout(
            xaxis=dict(type="category")
        )

        show_chart(fig, "time_day_orders")

    else:

        st.info(
            "Day-wise order information is not available "
            "in the current dataset."
        )


# ================================================================
# TAB 6: OPERATIONS ANALYSIS
# ================================================================

with tabs[5]:

    section_header(
        "Operational Efficiency Analysis",
        "Understand delivery operations, vehicle usage and delivery workload."
    )

    col1, col2 = st.columns(2)

    if has_column("Type_of_vehicle"):

        with col1:

            st.markdown("#### Vehicle Distribution")

            vehicle_data = (
                filtered_df["Type_of_vehicle"]
                .value_counts()
                .reset_index()
            )

            vehicle_data.columns = ["Vehicle", "Orders"]

            fig = px.pie(
                vehicle_data,
                names="Vehicle",
                values="Orders",
                hole=0.45,
                color_discrete_sequence=CHART_COLORS
            )

            show_chart(fig, "operations_vehicle")

        with col2:

            st.markdown("#### Delivery Time by Vehicle")

            vehicle_time = (
                filtered_df.groupby("Type_of_vehicle")
                ["Time_taken_min"]
                .mean()
                .reset_index()
                .sort_values("Time_taken_min", ascending=False)
            )

            fig = px.bar(
                vehicle_time,
                x="Type_of_vehicle",
                y="Time_taken_min",
                color="Time_taken_min",
                color_continuous_scale="Reds",
                labels={
                    "Type_of_vehicle": "Vehicle Type",
                    "Time_taken_min": "Delivery Time (minutes)"
                }
            )

            show_chart(fig, "operations_vehicle_time")

    if has_column("multiple_deliveries"):

        st.markdown("#### Multiple Deliveries Distribution")

        multiple_data = (
            filtered_df["multiple_deliveries"]
            .fillna(0)
            .value_counts()
            .sort_index()
            .reset_index()
        )

        multiple_data.columns = [
            "Multiple Deliveries",
            "Orders"
        ]

        fig = px.bar(
            multiple_data,
            x="Multiple Deliveries",
            y="Orders",
            color="Orders",
            color_continuous_scale="Blues"
        )

        show_chart(fig, "operations_multiple")

        st.markdown("#### Delivery Time by Number of Deliveries")

        multiple_time = (
            filtered_df.groupby("multiple_deliveries")
            ["Time_taken_min"]
            .mean()
            .reset_index()
            .sort_values("multiple_deliveries")
        )

        fig = px.bar(
            multiple_time,
            x="multiple_deliveries",
            y="Time_taken_min",
            color="Time_taken_min",
            color_continuous_scale="Reds",
            labels={
                "multiple_deliveries": "Number of Deliveries",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "operations_multiple_time")

    if has_column("Vehicle_condition"):

        st.markdown("#### Vehicle Condition Distribution")

        condition_data = (
            filtered_df["Vehicle_condition"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        condition_data.columns = ["Vehicle Condition", "Orders"]

        fig = px.bar(
            condition_data,
            x="Vehicle Condition",
            y="Orders",
            color="Orders",
            color_continuous_scale="Teal"
        )

        show_chart(fig, "operations_condition")


# ================================================================
# TAB 7: RIDER ANALYSIS
# ================================================================

with tabs[6]:

    section_header(
        "Delivery Partner Analysis",
        "Explore rider ratings, age and their relationship with delivery time."
    )

    col1, col2 = st.columns(2)

    if has_column("Delivery_person_Ratings"):

        with col1:

            st.markdown("#### Delivery Partner Rating Distribution")

            fig = px.histogram(
                filtered_df,
                x="Delivery_person_Ratings",
                nbins=20,
                color_discrete_sequence=["#2A9D8F"],
                labels={
                    "Delivery_person_Ratings": "Partner Rating"
                }
            )

            show_chart(fig, "rider_ratings")

        with col2:

            st.markdown("#### Partner Rating vs Delivery Time")

            fig = px.scatter(
                filtered_df.dropna(
                    subset=[
                        "Delivery_person_Ratings",
                        "Time_taken_min"
                    ]
                ),
                x="Delivery_person_Ratings",
                y="Time_taken_min",
                opacity=0.6,
                color_discrete_sequence=["#457B9D"],
                labels={
                    "Delivery_person_Ratings": "Partner Rating",
                    "Time_taken_min": "Delivery Time (minutes)"
                }
            )

            show_chart(fig, "rider_rating_scatter")

    if has_column("Delivery_person_Age"):

        st.markdown("#### Delivery Partner Age Distribution")

        fig = px.histogram(
            filtered_df,
            x="Delivery_person_Age",
            nbins=25,
            color_discrete_sequence=["#F4A261"],
            labels={
                "Delivery_person_Age": "Partner Age"
            }
        )

        show_chart(fig, "rider_age")

        st.markdown("#### Partner Age vs Delivery Time")

        fig = px.scatter(
            filtered_df.dropna(
                subset=[
                    "Delivery_person_Age",
                    "Time_taken_min"
                ]
            ),
            x="Delivery_person_Age",
            y="Time_taken_min",
            opacity=0.5,
            color_discrete_sequence=["#9B5DE5"],
            labels={
                "Delivery_person_Age": "Partner Age",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "rider_age_scatter")


# ================================================================
# TAB 8: COMBINED ANALYSIS
# ================================================================

with tabs[7]:

    section_header(
        "Combined Business Analysis",
        "Compare multiple operational factors to understand delivery patterns."
    )

    if (
        has_column("Road_traffic_density")
        and has_column("Type_of_vehicle")
    ):

        st.markdown("#### Traffic Density vs Vehicle Type")

        combined = (
            filtered_df.groupby(
                [
                    "Road_traffic_density",
                    "Type_of_vehicle"
                ]
            )
            .size()
            .reset_index(name="Orders")
        )

        fig = px.bar(
            combined,
            x="Road_traffic_density",
            y="Orders",
            color="Type_of_vehicle",
            barmode="stack",
            color_discrete_sequence=CHART_COLORS,
            labels={
                "Road_traffic_density": "Traffic Density",
                "Type_of_vehicle": "Vehicle Type",
                "Orders": "Number of Orders"
            }
        )

        show_chart(fig, "combined_traffic_vehicle")

    if (
        has_column("Weather_conditions")
        and has_column("Type_of_vehicle")
    ):

        st.markdown("#### Weather and Vehicle Delivery Performance")

        weather_vehicle = (
            filtered_df.groupby(
                [
                    "Weather_conditions",
                    "Type_of_vehicle"
                ]
            )["Time_taken_min"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            weather_vehicle,
            x="Weather_conditions",
            y="Time_taken_min",
            color="Type_of_vehicle",
            barmode="group",
            color_discrete_sequence=CHART_COLORS,
            labels={
                "Weather_conditions": "Weather",
                "Type_of_vehicle": "Vehicle Type",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "combined_weather_vehicle")

    if (
        has_column("Road_traffic_density")
        and has_column("Weather_conditions")
    ):

        st.markdown("#### Delivery Time: Traffic and Weather")

        combined_time = (
            filtered_df.groupby(
                [
                    "Road_traffic_density",
                    "Weather_conditions"
                ]
            )["Time_taken_min"]
            .mean()
            .reset_index()
        )

        fig = px.density_heatmap(
            combined_time,
            x="Road_traffic_density",
            y="Weather_conditions",
            z="Time_taken_min",
            histfunc="avg",
            color_continuous_scale="Reds",
            labels={
                "Road_traffic_density": "Traffic Density",
                "Weather_conditions": "Weather",
                "Time_taken_min": "Delivery Time (minutes)"
            }
        )

        show_chart(fig, "combined_heatmap")


# ================================================================
# TAB 9: BUSINESS INSIGHTS AND RECOMMENDATIONS
# ================================================================

with tabs[8]:

    section_header(
        "Business Insights and Recommendations",
        "Understand what the data tells us, why it matters and what the business can do next."
    )

    st.markdown("### 📊 Key Business Findings")

    st.caption(
        "These findings are calculated from the currently selected dashboard data."
    )

    # ------------------------------------------------------------
    # INSIGHT 1: DELIVERY PERFORMANCE
    # ------------------------------------------------------------

    st.markdown("#### 1. Delivery Performance")

    avg_time = filtered_df["Time_taken_min"].mean()
    median_time = filtered_df["Time_taken_min"].median()

    st.write(
        f"The average delivery time is **{avg_time:.2f} minutes**. "
        f"Half of the selected orders were completed in "
        f"**{median_time:.2f} minutes or less**."
    )

    st.markdown("**Why this matters**")

    st.write(
        "Delivery time affects the customer experience. "
        "A high average may indicate that some orders are taking "
        "longer than expected."
    )

    st.markdown("**What the business should do**")

    if avg_time > 35:

        st.warning(
            "The average delivery time in this selection is above "
            "35 minutes. The operations team should review delayed "
            "orders and check whether traffic, distance or delivery "
            "workload is contributing to the delay."
        )

    else:

        st.success(
            "The average delivery time in this selection is "
            "35 minutes or less. The business should continue "
            "monitoring delivery performance and investigate "
            "orders that take much longer than usual."
        )

    st.divider()

    # ------------------------------------------------------------
    # INSIGHT 2: TRAFFIC
    # ------------------------------------------------------------

    if has_column("Road_traffic_density"):

        st.markdown("#### 2. Road Traffic and Delivery Time")

        traffic_data = filtered_df.dropna(
            subset=[
                "Road_traffic_density",
                "Time_taken_min"
            ]
        )

        traffic_insight = (
            traffic_data.groupby("Road_traffic_density")
            ["Time_taken_min"]
            .agg(["mean", "count"])
            .sort_values("mean", ascending=False)
        )

        if not traffic_insight.empty:

            worst_traffic = traffic_insight.index[0]
            worst_traffic_time = traffic_insight.iloc[0]["mean"]
            worst_traffic_orders = int(
                traffic_insight.iloc[0]["count"]
            )

            fastest_traffic = traffic_insight.index[-1]
            fastest_traffic_time = traffic_insight.iloc[-1]["mean"]

            st.write(
                f"Orders recorded under **{worst_traffic}** traffic "
                f"have the highest average delivery time: "
                f"**{worst_traffic_time:.2f} minutes**. "
                f"This group contains {worst_traffic_orders:,} orders."
            )

            st.markdown("**Why this matters**")

            st.write(
                "Some traffic conditions are associated with longer "
                "delivery times. This can make delivery estimates "
                "less reliable during busy road conditions."
            )

            st.markdown("**What the business should do**")

            st.info(
                "The operations team should monitor orders during "
                f"**{worst_traffic}** traffic conditions. It can review "
                "delivery partner availability, restaurant preparation "
                "time and route choices. Delivery estimates should also "
                "allow for possible delays."
            )

            st.caption(
                f"Comparison: {fastest_traffic} traffic has an average "
                f"delivery time of {fastest_traffic_time:.2f} minutes. "
                "These are observed averages, not proof that traffic "
                "alone caused the difference."
            )

    st.divider()

    # ------------------------------------------------------------
    # INSIGHT 3: WEATHER
    # ------------------------------------------------------------

    if has_column("Weather_conditions"):

        st.markdown("#### 3. Weather and Delivery Time")

        weather_data = filtered_df.dropna(
            subset=[
                "Weather_conditions",
                "Time_taken_min"
            ]
        )

        weather_insight = (
            weather_data.groupby("Weather_conditions")
            ["Time_taken_min"]
            .agg(["mean", "count"])
            .sort_values("mean", ascending=False)
        )

        if not weather_insight.empty:

            worst_weather = weather_insight.index[0]
            worst_weather_time = weather_insight.iloc[0]["mean"]
            weather_orders = int(
                weather_insight.iloc[0]["count"]
            )

            st.write(
                f"**{worst_weather}** has the highest average "
                f"delivery time at **{worst_weather_time:.2f} minutes** "
                f"across {weather_orders:,} orders."
            )

            st.markdown("**Why this matters**")

            st.write(
                "Weather conditions may affect travel and delivery "
                "planning. Customers may receive their orders later "
                "if delivery estimates do not account for these conditions."
            )

            st.markdown("**What the business should do**")

            st.info(
                "The business should monitor weather conditions and "
                "plan delivery partner availability accordingly. "
                "When delays are expected, customers should receive "
                "realistic delivery estimates and timely updates."
            )

    st.divider()

    # ------------------------------------------------------------
    # INSIGHT 4: DELIVERY DISTANCE
    # ------------------------------------------------------------

    if has_column("Distance_km"):

        st.markdown("#### 4. Delivery Distance and Time")

        distance_data = filtered_df.dropna(
            subset=["Distance_km", "Time_taken_min"]
        )

        if (
            len(distance_data) >= 2
            and distance_data["Distance_km"].nunique() > 1
        ):

            correlation = distance_data[
                ["Distance_km", "Time_taken_min"]
            ].corr().iloc[0, 1]

            st.write(
                f"The correlation between delivery distance and "
                f"delivery time is **{correlation:.3f}**."
            )

            st.markdown("**Why this matters**")

            if pd.notna(correlation) and correlation > 0.5:

                st.write(
                    "The selected data shows a strong positive "
                    "relationship. Longer delivery distances tend "
                    "to be associated with longer delivery times."
                )

            elif pd.notna(correlation) and correlation > 0:

                st.write(
                    "The selected data shows a positive relationship, "
                    "but distance is not the only factor related to "
                    "delivery time."
                )

            elif pd.notna(correlation) and correlation < 0:

                st.write(
                    "The selected data shows a negative relationship. "
                    "Distance alone does not explain the delivery "
                    "time pattern in this selection."
                )

            else:

                st.write(
                    "The selected data shows little or no linear "
                    "relationship between distance and delivery time."
                )

            st.markdown("**What the business should do**")

            st.info(
                "Review longer delivery routes, restaurant coverage "
                "and delivery partner availability. Compare distance "
                "with traffic and weather before deciding how to "
                "improve delivery planning."
            )

            st.caption(
                "Correlation describes a relationship between two "
                "variables. It does not prove that distance alone "
                "causes a change in delivery time."
            )

        else:

            st.info(
                "There is not enough variation in delivery distance "
                "to calculate a useful correlation for this selection."
            )

    st.divider()

    # ------------------------------------------------------------
    # INSIGHT 5: BUSY ORDER PERIODS
    # ------------------------------------------------------------

    if has_column("Order_Hour"):

        st.markdown("#### 5. Busy Order Periods")

        hourly_insight = (
            filtered_df.dropna(subset=["Order_Hour"])
            .groupby("Order_Hour")
            .size()
            .sort_values(ascending=False)
        )

        if not hourly_insight.empty:

            busiest_hour = hourly_insight.index[0]
            busiest_orders = int(hourly_insight.iloc[0])

            st.write(
                f"The highest number of orders was recorded at "
                f"**{int(busiest_hour):02d}:00**, with "
                f"**{busiest_orders:,} orders**."
            )

            st.markdown("**Why this matters**")

            st.write(
                "A high number of orders in a short period can "
                "increase the workload for restaurants and delivery "
                "partners."
            )

            st.markdown("**What the business should do**")

            st.info(
                "Use hourly order patterns to plan delivery partner "
                "availability and restaurant operations before busy "
                "periods. Monitor whether delivery times also increase "
                "during these hours."
            )

    st.divider()

    # ------------------------------------------------------------
    # INSIGHT 6: MULTIPLE DELIVERIES
    # ------------------------------------------------------------

    if has_column("multiple_deliveries"):

        st.markdown("#### 6. Multiple Delivery Assignments")

        multiple_data = filtered_df.dropna(
            subset=[
                "multiple_deliveries",
                "Time_taken_min"
            ]
        )

        multiple_insight = (
            multiple_data.groupby("multiple_deliveries")
            ["Time_taken_min"]
            .agg(["mean", "count"])
            .sort_values("mean", ascending=False)
        )

        if not multiple_insight.empty:

            highest_group = multiple_insight.index[0]
            highest_group_time = multiple_insight.iloc[0]["mean"]

            st.write(
                f"The group with **{highest_group}** multiple deliveries "
                f"has the highest average delivery time at "
                f"**{highest_group_time:.2f} minutes**."
            )

            st.markdown("**Why this matters**")

            st.write(
                "When a delivery partner handles multiple orders, "
                "the time required to complete all deliveries may "
                "increase."
            )

            st.markdown("**What the business should do**")

            st.info(
                "Review how multiple orders are grouped and assigned. "
                "Check whether delivery routes are practical and "
                "whether combining orders creates unnecessary delays."
            )

            st.caption(
                "Compare the number of orders in each group before "
                "making operational decisions."
            )

    st.divider()

    # ------------------------------------------------------------
    # BUSINESS ACTION PLAN
    # ------------------------------------------------------------

    st.markdown("### 🎯 Recommended Business Action Plan")

    st.write(
        "Based on the patterns in this dataset, the business can "
        "focus on the following practical actions:"
    )

    action_items = [
        (
            "1. Improve delivery planning",
            "Use traffic, distance and weather information to make "
            "delivery estimates more realistic."
        ),
        (
            "2. Prepare for busy hours",
            "Study hourly order volume and plan delivery partner "
            "availability before demand increases."
        ),
        (
            "3. Review long-distance orders",
            "Check longer routes and restaurant coverage to identify "
            "opportunities to improve delivery planning."
        ),
        (
            "4. Monitor multiple deliveries",
            "Review combined order assignments and check whether "
            "they increase delivery time."
        ),
        (
            "5. Improve customer communication",
            "Provide realistic delivery estimates and notify customers "
            "when delays are expected."
        ),
        (
            "6. Track performance regularly",
            "Monitor average delivery time and compare results across "
            "cities, traffic conditions and order periods."
        )
    ]

    for title, description in action_items:

        with st.container(border=True):

            st.markdown(f"**{title}**")
            st.write(description)

    st.markdown("---")

    st.caption(
        "Business recommendations are based on patterns in the "
        "selected dataset. They should be tested against real "
        "operational results before implementation."
    )


# ================================================================
# TAB 10: DATA EXPLORER
# ================================================================

with tabs[9]:

    section_header(
        "Dataset Explorer",
        "Inspect the filtered dataset, review summary statistics and download data."
    )

    st.markdown("#### Filtered Dataset")

    st.write(
        f"Records: {len(filtered_df):,} | "
        f"Columns: {len(filtered_df.columns)}"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        height=420
    )

    st.markdown("#### Descriptive Statistics")

    st.dataframe(
        filtered_df.describe(include="all").T,
        use_container_width=True
    )

    st.markdown("#### Missing Values")

    missing_values = (
        filtered_df.isnull()
        .sum()
        .reset_index()
    )

    missing_values.columns = [
        "Column",
        "Missing Values"
    ]

    missing_values = missing_values[
        missing_values["Missing Values"] > 0
    ]

    if missing_values.empty:

        st.success(
            "No missing values in the filtered dataset."
        )

    else:

        st.dataframe(
            missing_values,
            use_container_width=True
        )

    st.markdown("#### Download Filtered Data")

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered Dataset",
        data=csv_data,
        file_name="zomato_filtered_data.csv",
        mime="text/csv"
    )


# ================================================================
# 12. FOOTER
# ================================================================

st.markdown("---")

with st.container():

    st.caption(
        "Zomato Food Delivery Analytics | "
        "Built with Python, Pandas, Streamlit and Plotly"
    )

    st.caption(
        "Portfolio Project | Data Analytics and Business Intelligence"
    )
