
import streamlit as st

# =====================================================
# ZOMATO FOOD DELIVERY ANALYTICS & PREDICTION
# MAIN APPLICATION
# =====================================================

st.set_page_config(
    page_title="Zomato Food Delivery Analytics & Prediction",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# HOME PAGE
# =====================================================

def home():

    st.title("🍔 Zomato Food Delivery Analytics & Prediction")

    st.markdown(
        """
        ### End-to-End Data Analytics and Machine Learning Project

        This project explores food delivery operations using
        data analytics, SQL, data visualization and machine learning.

        Use the sidebar to explore the two applications.
        """
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Analytics Dashboard")

        st.write(
            """
            Explore food delivery data through interactive
            dashboards, business KPIs, visualizations,
            operational analysis and business insights.
            """
        )

    with col2:
        st.subheader("🤖 ML Delivery Time Prediction")

        st.write(
            """
            Estimate food delivery time using a trained
            Gradient Boosting model and 15 input features.
            """
        )

    st.divider()

    st.subheader("🛠️ Technology Stack")

    st.write(
        "Python | Pandas | NumPy | PostgreSQL | "
        "Scikit-learn | Plotly | Streamlit"
    )

    st.divider()

    st.caption(
        "Portfolio Project | Data Analytics | Business Intelligence | Machine Learning"
    )


# =====================================================
# APPLICATION NAVIGATION
# =====================================================

pages = [
    st.Page(
        home,
        title="Home",
        icon="🏠",
        default=True
    ),

    st.Page(
        "dashboard/food_delivery_analytics_dashboard.py",
        title="Analytics Dashboard",
        icon="📊"
    ),

    st.Page(
        "src/delivery_time_prediction.py",
        title="ML Prediction",
        icon="🤖"
    )
]

navigation = st.navigation(pages)

navigation.run()
