# Zomato Food Delivery Analytics & Delivery Time Prediction

An end-to-end Data Analytics and Machine Learning project that analyzes food delivery operations, identifies factors associated with delivery delays, and predicts estimated food delivery time using machine learning.

This project combines Python, PostgreSQL, data visualization, and Streamlit to transform raw food delivery data into meaningful business insights.

---

## Project Overview

Food delivery time can be influenced by several operational factors, including traffic conditions, weather, delivery distance, order time, and multiple deliveries.

This project explores these factors through data analysis and builds a machine learning model to estimate the time required to deliver a food order.

### Project Objectives

- Understand and clean raw food delivery data.
- Perform Exploratory Data Analysis (EDA).
- Analyze operational performance using PostgreSQL.
- Identify factors associated with longer delivery times.
- Build and evaluate machine learning regression models.
- Develop an interactive analytics dashboard.
- Build a delivery time prediction application.
- Present meaningful business insights and recommendations.

---

## Live Application

**[Open Zomato Food Delivery Analytics & Delivery Time Prediction](YOUR_MAIN_STREAMLIT_APP_URL)**

The combined Streamlit application includes three sections:

- **Home:** Project introduction and application navigation.
- **Analytics Dashboard:** Interactive business analytics, KPIs, visualizations, and operational insights.
- **Delivery Time Prediction:** Estimates food delivery duration in minutes using a trained Gradient Boosting model.

---

## Project Workflow

```mermaid
flowchart TD
    A["Raw Zomato Dataset"] --> B["Data Understanding"]
    B --> C["Data Cleaning"]
    C --> D["Feature Engineering"]
    D --> E["Exploratory Data Analysis"]

    E --> F["SQL Analysis using PostgreSQL"]
    E --> G["Machine Learning Model Building"]

    F --> H["Business Insights"]
    G --> I["Model Evaluation"]

    H --> J["Streamlit Analytics Dashboard"]
    I --> K["Delivery Time Prediction"]

    J --> L["Final Project Documentation"]
    K --> L
```

---

## Dataset Information

The project uses a food delivery dataset containing information about orders, delivery personnel, restaurants, locations, weather, traffic, and delivery duration.

### Dataset Summary

| Dataset | Records | Columns |
|---|---:|---:|
| Cleaned Dataset | 45,584 | 20 |
| Feature-Engineered Dataset | 41,944 | 29 |

**Target Variable:** `Time_taken_min`

**Date Range:** February 11, 2022 – April 6, 2022

The feature-engineered dataset contains fewer records than the cleaned dataset following additional data processing and feature preparation.

### Important Features

- Delivery person age and ratings
- Restaurant and delivery location coordinates
- Weather conditions
- Road traffic density
- Vehicle condition
- Type of order and vehicle
- Multiple deliveries
- Festival information
- City
- Order time
- Delivery time

---

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Database | PostgreSQL |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Development | Jupyter Notebook, VS Code |
| Application | Streamlit |
| Version Control | Git, GitHub |

---

## Project Structure

```text
zomato-Food-delivery-analysis/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── raw/
│   │   └── Zomato Dataset.csv
│   │
│   └── processed/
│       ├── zomato_clean.csv
│       └── zomato_featured.csv
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_exploratory_analysis.ipynb
│   ├── 05_model_building.ipynb
│   ├── 06_model_evaluation.ipynb
│   ├── 07_insights.ipynb
│   └── 08_test_data_cleaning.ipynb
│
├── src/
│   └── delivery_time_prediction.py
│
├── dashboard/
│   └── food_delivery_analytics_dashboard.py
│
├── models/
│   ├── zomato_baseline_candidate.joblib
│   ├── zomato_delivery_time_model.joblib
│   └── zomato_model_details.joblib
│
├── reports/
│   └── business_insights.md
│
└── sql/
    ├── 01_create_table.sql
    ├── 02_data_checks.sql
    └── 03_analysis_queries.sql
```

---

## Exploratory Data Analysis

Exploratory Data Analysis was performed to understand delivery operations and identify patterns in the dataset.

### Analysis Areas

- Delivery time distribution
- Weather conditions and delivery duration
- Road traffic and delivery performance
- Order time and delivery patterns
- Delivery distance analysis
- Vehicle and delivery personnel analysis
- Multiple deliveries
- Festival and city-wise analysis
- Relationships between numerical variables

---

## SQL Analysis using PostgreSQL

PostgreSQL was used to perform structured queries and analyze food delivery operations.

### Key Business Metrics

| Metric | Result |
|---|---:|
| Total Orders | 45,584 |
| Average Delivery Time | 26.29 minutes |
| Median Delivery Time | 26 minutes |
| Minimum Delivery Time | 10 minutes |
| Maximum Delivery Time | 54 minutes |
| Standard Deviation | 9.38 minutes |

### Key SQL Findings

1. Approximately 70.16% of orders were delivered within 30 minutes.
2. Orders under Jam traffic had an average delivery time of 31.18 minutes.
3. Cloudy weather had an average delivery time of 28.92 minutes.
4. Orders involving multiple deliveries showed longer average delivery times.
5. Festival orders had a higher average delivery time than non-festival orders.
6. The highest average delivery time by order hour was observed around 8 PM.

These findings show associations in the dataset and should not be interpreted as proof of causation.

For detailed analysis, see [`reports/business_insights.md`](reports/business_insights.md).

---

## Machine Learning – Delivery Time Prediction

The objective of the machine learning component is to predict the estimated food delivery duration in minutes.

**Target Variable:** `Time_taken_min`

The model uses order-related, location, weather, traffic, and other available features to estimate delivery duration.

### Model Development

The following regression algorithms were evaluated:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor
- Gradient Boosting Regressor

**Selected Model:** Gradient Boosting Regressor

The model was selected based on cross-validation Mean Absolute Error (MAE).

### Model Evaluation

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Gradient Boosting | 5.323 | 6.717 | 0.488 |
| Random Forest | 5.494 | 7.019 | 0.441 |
| Linear Regression | 5.991 | 7.446 | 0.371 |
| Decision Tree | 7.361 | 9.610 | -0.048 |

### Best Model Performance

- **MAE:** 5.323 minutes
- **RMSE:** 6.717 minutes
- **R² Score:** 0.488

The selected model achieved an average absolute prediction error of approximately 5.32 minutes on the test dataset.

The prediction is an estimate, not a guaranteed delivery duration.

---

## Streamlit Application

The project includes a combined Streamlit application with sidebar navigation.

### 1. Analytics Dashboard

Features include:

- Interactive filters
- Key business performance indicators
- Order distribution analysis
- Traffic and weather analysis
- Delivery distance analysis
- Time-based analysis
- Delivery operations analysis
- Delivery personnel analysis
- Business insights
- Data explorer

### 2. Delivery Time Prediction

Features include:

- Interactive prediction form
- Delivery-related input features
- Trained Gradient Boosting model
- Estimated delivery time in minutes

### Run the Application Locally

From the project root directory:

```bash
streamlit run app.py
```

Use the sidebar to navigate between Home, Analytics Dashboard, and Delivery Time Prediction.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd zomato-Food-delivery-analysis
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

**Note:** The analytics and prediction applications require the processed datasets and trained model files to be available in their respective project folders.

---

## Business Recommendations

Based on the analysis, the following operational improvements may help food delivery businesses:

1. Monitor delivery performance during peak traffic hours.
2. Improve delivery planning for high-traffic areas.
3. Consider weather conditions when estimating delivery time.
4. Review multiple-order allocation to reduce delivery delays.
5. Monitor delivery performance during festival periods.
6. Use historical delivery data to improve operational planning.

These recommendations are based on observed patterns and should be validated with additional operational data.

---

## Limitations

- The dataset covers a limited date range.
- Some records contain missing values.
- Delivery time predictions are estimates and may differ from actual delivery times.
- The model's R² score indicates that there is room for improvement.
- Some operational factors may not be available when an order is initially placed.
- Observed relationships do not establish causation.

---

## Future Improvements

- Improve model performance through additional feature engineering.
- Evaluate advanced regression algorithms.
- Incorporate real-time traffic and weather information.
- Expand the dataset with more recent delivery records.
- Improve prediction monitoring and model explainability.
- Enhance the application with additional operational analytics.

---

## Author

**Raju Punyamurthi**

B.Tech – Computer Science and Engineering (2025)

Interested in Data Analytics, Business Intelligence, and Machine Learning.

---

## Acknowledgements

Thanks to the dataset contributors and the open-source Python community for providing the tools and resources used in this project.