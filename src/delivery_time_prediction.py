
# ================================================================
# PROJECT: ZOMATO FOOD DELIVERY TIME PREDICTION
# FILE: src/app.py
#
# OBJECTIVE:
# Estimate food delivery time at order placement.
#
# SELECTED MODEL:
# Gradient Boosting Regressor
#
# INPUT FEATURES:
# 9 Numerical Features
# 6 Categorical Features
# TOTAL: 15 FEATURES
# ================================================================


# 1. IMPORT LIBRARIES

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from sklearn.preprocessing import OneHotEncoder


# 2. PAGE CONFIGURATION

st.set_page_config(
    page_title="Zomato Delivery Time Prediction",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)


# 3. PROJECT PATHS

PROJECT_ROOT = Path(__file__).resolve().parents[1]

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "zomato_baseline_candidate.joblib"
)


# 4. FEATURE DEFINITIONS

NUMERICAL_FEATURES = [
    "Restaurant_latitude",
    "Restaurant_longitude",
    "Delivery_location_latitude",
    "Delivery_location_longitude",
    "Distance_km",
    "Order_Hour",
    "Order_Day_Number",
    "Order_Month",
    "Is_Weekend"
]

CATEGORICAL_FEATURES = [
    "Weather_conditions",
    "Road_traffic_density",
    "Type_of_order",
    "Festival",
    "City",
    "Order_Time_Period"
]

ALL_FEATURES = NUMERICAL_FEATURES + CATEGORICAL_FEATURES


# 5. CUSTOM APPLICATION DESIGN

st.markdown(
    """
<style>

/* Main background */
.stApp {
    background-color: #F3F5F8;
}

/* Main content width */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #202124;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Main title */
.main-heading {
    color: #B71C2C !important;
    font-size: 36px !important;
    font-weight: 900 !important;
    text-align: center;
    margin-bottom: 12px;
}

/* Main description */
.main-description {
    color: #424242 !important;
    font-size: 16px !important;
    line-height: 1.8;
    text-align: center;
    max-width: 850px;
    margin: 0 auto 25px auto;
}

/* Section heading */
.section-heading {
    background-color: #252525;
    color: #FFFFFF !important;
    padding: 16px 20px;
    border-left: 6px solid #E53945;
    border-radius: 8px;
    font-size: 21px !important;
    font-weight: 800 !important;
    margin-top: 20px;
    margin-bottom: 10px;
}

/* Section description */
.section-description {
    color: #424242 !important;
    font-size: 14px !important;
    line-height: 1.7;
    margin: 5px 0 18px 2px;
}

/* Form */
[data-testid="stForm"] {
    background-color: #FFFFFF;
    padding: 24px;
    border: 1px solid #DDDDDD;
    border-radius: 14px;
}

/* Input labels */
[data-testid="stWidgetLabel"] p {
    color: #252525 !important;
    font-weight: 650 !important;
}

/* Prediction metric */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 22px;
    border: 1px solid #DDDDDD;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #333333 !important;
    font-size: 16px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #B71C2C !important;
    font-size: 42px !important;
    font-weight: 900 !important;
}

/* Submit button */
div[data-testid="stFormSubmitButton"] button {
    background-color: #B71C2C;
    color: #FFFFFF;
    font-weight: 800;
    border-radius: 9px;
    border: none;
    min-height: 50px;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background-color: #8E1522;
    color: #FFFFFF;
}

/* Footer */
.footer {
    color: #555555;
    text-align: center;
    font-size: 13px;
    line-height: 1.8;
    padding: 15px;
}

</style>
""",
    unsafe_allow_html=True
)


# 6. SECTION HEADING HELPER

def show_section(title, description):

    st.markdown(
        f"<div class='section-heading'>{title}</div>"
        f"<div class='section-description'>{description}</div>",
        unsafe_allow_html=True
    )


# 7. FIND ONE-HOT ENCODER

def find_onehot_encoder(obj):

    if isinstance(obj, OneHotEncoder):
        return obj

    if hasattr(obj, "named_steps"):

        for step in obj.named_steps.values():

            result = find_onehot_encoder(step)

            if result is not None:
                return result

    if hasattr(obj, "transformers_"):

        for _, transformer, _ in obj.transformers_:

            if isinstance(transformer, str):
                continue

            result = find_onehot_encoder(transformer)

            if result is not None:
                return result

    if hasattr(obj, "steps"):

        for _, step in obj.steps:

            result = find_onehot_encoder(step)

            if result is not None:
                return result

    return None


# 8. LOAD TRAINED MODEL

@st.cache_resource
def load_model():

    if not MODEL_PATH.exists():

        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}"
        )

    # Load the complete saved ML pipeline
    model = joblib.load(MODEL_PATH)

    # Find fitted OneHotEncoder
    encoder = find_onehot_encoder(model)

    if encoder is None:

        raise ValueError(
            "OneHotEncoder was not found in the saved model."
        )

    categories = encoder.categories_

    if len(categories) != len(CATEGORICAL_FEATURES):

        raise ValueError(
            "Expected six categorical features, "
            "but the encoder contains a different number."
        )

    # Extract dropdown options
    categorical_options = {}

    for column, values in zip(
        CATEGORICAL_FEATURES,
        categories
    ):

        categorical_options[column] = [
            str(value) for value in values
        ]

        if not categorical_options[column]:

            raise ValueError(
                f"No category options found for {column}."
            )

    return model, categorical_options


# 9. LOAD MODEL SAFELY

try:

    model, categorical_options = load_model()

except Exception as error:

    st.error(
        "Unable to load the trained Machine Learning model."
    )

    st.warning(
        "Please verify the model file and the package "
        "versions used during model training."
    )

    st.code(str(error))

    st.stop()


# 10. APPLICATION HEADER

st.markdown(
    "<div class='main-heading'>"
    "🍔 ZOMATO FOOD DELIVERY TIME PREDICTION"
    "</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='main-description'>"
    "An interactive Machine Learning application developed "
    "to estimate food delivery time at the moment an order is placed."
    "<br><br>"
    "The model analyzes delivery distance, location, order timing, "
    "weather conditions, road traffic and other order-related "
    "information to generate an estimated delivery duration."
    "</div>",
    unsafe_allow_html=True
)

st.divider()


# 11. SIDEBAR INFORMATION

with st.sidebar:

    st.title("🍔 ZOMATO")

    st.caption("FOOD DELIVERY ANALYTICS")

    st.divider()

    st.subheader("About This Application")

    st.write(
        "This application predicts estimated food "
        "delivery duration using a trained "
        "Machine Learning model."
    )

    st.divider()

    st.subheader("Model Information")

    st.write("**Algorithm**")
    st.write("Gradient Boosting Regressor")

    st.write("**Target Variable**")
    st.write("Time_taken_min")

    st.write("**Prediction Scenario**")
    st.write("At Order Placement")

    st.divider()

    st.subheader("Model Features")

    st.write("9 Numerical Features")
    st.write("6 Categorical Features")

    st.divider()

    st.subheader("Technology Stack")

    st.write(
        "Python, Pandas, Scikit-learn, "
        "Joblib and Streamlit"
    )

    st.divider()

    st.caption("Machine Learning Portfolio Project")


# 12. ORDER INFORMATION INTRODUCTION

show_section(
    "📋 ORDER INFORMATION",
    "Enter the restaurant location, customer delivery location, "
    "order timing and environmental conditions. These details are "
    "passed to the trained model to estimate the expected delivery time."
)


# 13. INPUT FORM

with st.form("delivery_prediction_form"):

    # ------------------------------------------------------------
    # A. LOCATION INFORMATION
    # ------------------------------------------------------------

    show_section(
        "📍 LOCATION INFORMATION",
        "Provide the restaurant and customer delivery coordinates. "
        "Enter the estimated distance between both locations "
        "to describe the delivery journey."
    )

    location_col1, location_col2 = st.columns(2)

    with location_col1:

        restaurant_latitude = st.number_input(
            "Restaurant Latitude",
            value=17.3850,
            format="%.6f"
        )

        restaurant_longitude = st.number_input(
            "Restaurant Longitude",
            value=78.4867,
            format="%.6f"
        )

    with location_col2:

        delivery_latitude = st.number_input(
            "Delivery Location Latitude",
            value=17.4000,
            format="%.6f"
        )

        delivery_longitude = st.number_input(
            "Delivery Location Longitude",
            value=78.5000,
            format="%.6f"
        )

    distance_km = st.number_input(
        "Restaurant to Customer Distance (KM)",
        min_value=0.0,
        max_value=100.0,
        value=5.0,
        step=0.5
    )

    st.divider()

    # ------------------------------------------------------------
    # B. ORDER TIME INFORMATION
    # ------------------------------------------------------------

    show_section(
        "🕒 ORDER TIME INFORMATION",
        "Specify when the customer places the order. "
        "Select the order hour, day number, month, "
        "time period and weekend status."
    )

    time_col1, time_col2, time_col3 = st.columns(3)

    with time_col1:

        order_hour = st.selectbox(
            "Order Hour",
            options=list(range(24)),
            index=12
        )

    with time_col2:

        order_day = st.selectbox(
            "Order Day Number",
            options=list(range(7)),
            index=0,
            help="Use the same day-number convention as model training."
        )

    with time_col3:

        order_month = st.selectbox(
            "Order Month",
            options=list(range(1, 13)),
            index=6
        )

    time_col4, time_col5 = st.columns(2)

    with time_col4:

        order_time_period = st.selectbox(
            "Order Time Period",
            options=categorical_options["Order_Time_Period"]
        )

    with time_col5:

        is_weekend = st.selectbox(
            "Is Weekend?",
            options=[0, 1],
            format_func=lambda value: (
                "Yes" if value == 1 else "No"
            )
        )

    st.divider()

    # ------------------------------------------------------------
    # C. ORDER CONDITIONS
    # ------------------------------------------------------------

    show_section(
        "🌦️ ORDER CONDITIONS",
        "Select the environmental and order-related conditions "
        "available at order placement. These include weather, "
        "road traffic, order type, festival status and city."
    )

    condition_col1, condition_col2 = st.columns(2)

    with condition_col1:

        weather = st.selectbox(
            "Weather Conditions",
            options=categorical_options["Weather_conditions"]
        )

        traffic = st.selectbox(
            "Road Traffic Density",
            options=categorical_options["Road_traffic_density"]
        )

        order_type = st.selectbox(
            "Type of Order",
            options=categorical_options["Type_of_order"]
        )

    with condition_col2:

        festival = st.selectbox(
            "Festival",
            options=categorical_options["Festival"]
        )

        city = st.selectbox(
            "City",
            options=categorical_options["City"]
        )

    st.divider()

    # PREDICTION BUTTON

    predict_button = st.form_submit_button(
        "🚀 PREDICT DELIVERY TIME",
        use_container_width=True
    )


# 14. GENERATE PREDICTION

if predict_button:

    try:

        # Prepare input DataFrame
        # Feature names match the model-building notebook.

        input_data = pd.DataFrame(
            [{
                "Restaurant_latitude": restaurant_latitude,
                "Restaurant_longitude": restaurant_longitude,
                "Delivery_location_latitude": delivery_latitude,
                "Delivery_location_longitude": delivery_longitude,
                "Distance_km": distance_km,
                "Order_Hour": order_hour,
                "Order_Day_Number": order_day,
                "Order_Month": order_month,
                "Is_Weekend": is_weekend,
                "Weather_conditions": weather,
                "Road_traffic_density": traffic,
                "Type_of_order": order_type,
                "Festival": festival,
                "City": city,
                "Order_Time_Period": order_time_period
            }],
            columns=ALL_FEATURES
        )

        # Generate model prediction

        prediction = float(
            model.predict(input_data)[0]
        )

        if not pd.notna(prediction):

            raise ValueError(
                "The model returned an invalid prediction."
            )

        # Prevent negative time display

        prediction = max(0.0, prediction)

        # Convert minutes into minutes and seconds

        total_seconds = round(prediction * 60)

        estimated_minutes, estimated_seconds = divmod(
            total_seconds,
            60
        )

        # --------------------------------------------------------
        # 15. DISPLAY PREDICTION RESULT
        # --------------------------------------------------------

        st.divider()

        show_section(
            "🎯 DELIVERY TIME PREDICTION",
            "The trained Gradient Boosting model has generated "
            "an estimated delivery duration based on the "
            "information provided."
        )

        # Main prediction metric

        result_col1, result_col2, result_col3 = st.columns(
            [1, 2, 1]
        )

        with result_col2:

            st.metric(
                label="ESTIMATED DELIVERY TIME",
                value=f"{prediction:.1f} min"
            )

        # Additional result information

        detail_col1, detail_col2 = st.columns(2)

        with detail_col1:

            st.metric(
                "Estimated Minutes",
                f"{estimated_minutes} min"
            )

        with detail_col2:

            st.metric(
                "Additional Seconds",
                f"{estimated_seconds} sec"
            )

        st.success(
            "Delivery time prediction generated successfully!"
        )

        st.info(
            "This is a model-based estimate, not a guaranteed "
            "delivery time. Actual delivery duration may vary "
            "depending on restaurant preparation, traffic "
            "and weather conditions."
        )

        # Display submitted information

        with st.expander("View Submitted Order Information"):

            st.dataframe(
                input_data,
                use_container_width=True,
                hide_index=True
            )

    except Exception as error:

        st.error(
            "Unable to generate the delivery time prediction."
        )

        st.code(str(error))


# 16. APPLICATION FOOTER

st.divider()

st.markdown(
    "<div class='footer'>"
    "<strong>Zomato Food Delivery Time Prediction</strong>"
    "<br>"
    "Built using Python | Pandas | Scikit-learn | Streamlit"
    "<br>"
    "Machine Learning Portfolio Project"
    "</div>",
    unsafe_allow_html=True
)
