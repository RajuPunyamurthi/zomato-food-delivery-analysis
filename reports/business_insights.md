# Zomato Food Delivery Analytics – Business Insights Report

## 1. Project Overview

This project analyzes food delivery operations to identify factors that influence delivery time and understand delivery performance.

The analysis uses Python, Pandas, SQL, PostgreSQL, Power BI, Streamlit, and Machine Learning.

## 2. Business Objective

The main objectives are:

- Analyze overall food delivery performance.
- Understand the impact of traffic and weather conditions.
- Compare delivery performance across cities and vehicle types.
- Identify factors associated with longer delivery times.
- Analyze hourly, daily, and monthly delivery trends.
- Generate actionable business insights.

## 3. Dataset Overview

| Description | Value |
|---|---:|
| Total Orders | 45,584 |
| Unique Orders | 45,584 |
| Average Delivery Time | 26.29 minutes |
| Median Delivery Time | 26 minutes |
| Minimum Delivery Time | 10 minutes |
| Maximum Delivery Time | 54 minutes |
| Standard Deviation | 9.38 minutes |

## 4. Key Business Insights

### 4.1 Traffic Analysis

- Orders during Jam traffic have the highest average delivery time of 31.18 minutes.
- Low traffic has the lowest average delivery time of 21.27 minutes.
- Traffic conditions appear to have a strong association with delivery time.

### 4.2 Weather Analysis

- Cloudy weather has an average delivery time of 28.92 minutes.
- Fog has an average delivery time of 28.91 minutes.
- Sunny weather has the lowest average delivery time of 21.86 minutes.

### 4.3 City Analysis

- Semi-Urban deliveries have an average of 49.73 minutes.
- Metropolitan deliveries average 27.31 minutes.
- Urban deliveries average 22.98 minutes.

Note: Semi-Urban contains only 164 orders, so this result should be interpreted cautiously.

### 4.4 Order Type Analysis

- Meal orders average 26.42 minutes.
- Snack orders average 26.29 minutes.
- Buffet orders average 26.28 minutes.
- Drinks orders average 26.19 minutes.

Delivery time differences between order types are small.

### 4.5 Vehicle Analysis

- Motorcycle deliveries average 27.61 minutes.
- Scooter deliveries average 24.48 minutes.
- Electric scooter deliveries average 24.47 minutes.
- Bicycle deliveries average 26.43 minutes.

Bicycle orders have a very small sample size of 68.

### 4.6 Multiple Deliveries Analysis

- Zero additional deliveries: 22.88 minutes.
- One additional delivery: 26.85 minutes.
- Two additional deliveries: 40.45 minutes.
- Three additional deliveries: 47.82 minutes.

Orders involving more deliveries are associated with longer delivery times.

### 4.7 Festival Analysis

- Festival orders average 45.52 minutes.
- Non-festival orders average 25.98 minutes.

Festival periods may create additional operational pressure.

### 4.8 Hourly Analysis

- The highest average delivery time occurs at 20:00, at 31.19 minutes.
- The 21:00 average is 31.09 minutes.
- The evening period shows relatively longer delivery times.

### 4.9 Day-wise Analysis

- Wednesday has the highest average delivery time at 27.76 minutes.
- Thursday has the lowest average delivery time at 25.18 minutes.

### 4.10 Monthly Analysis

Average delivery times remain relatively stable:

- February 2022: 26.53 minutes.
- March 2022: 26.28 minutes.
- April 2022: 26.12 minutes.

The dataset covers only part of February and April.

### 4.11 Delivery Rating Analysis

Lower delivery-person rating groups generally show higher average delivery times in this dataset.

This is an observed relationship, not proof that ratings cause delays.

### 4.12 Pickup Delay Analysis

- Records with both order and pickup times: 43,012.
- Valid same-day records: 42,592.
- Average pickup delay: 9.95 minutes.

A total of 420 records have pickup times earlier than order times and were excluded from the average calculation.

### 4.13 Delivery Time Distribution

| Delivery Time Group | Orders | Percentage |
|---|---:|---:|
| Up to 20 minutes | 14,149 | 31.04% |
| 21–30 minutes | 17,833 | 39.12% |
| 31–40 minutes | 9,565 | 20.98% |
| Above 40 minutes | 4,037 | 8.86% |

Approximately 70.16% of orders were delivered within 30 minutes.

## 5. Business Recommendations

1. Improve delivery planning during high-traffic periods.
2. Monitor delivery performance during festivals.
3. Review order allocation when delivery partners handle multiple deliveries.
4. Investigate longer delivery times in Semi-Urban areas using additional data.
5. Monitor evening delivery operations.
6. Track pickup delays to identify restaurant preparation or dispatch bottlenecks.

## 6. Data Limitations

- Some columns contain missing values.
- The dataset covers a limited date range.
- Semi-Urban and bicycle categories have relatively few records.
- The meaning of vehicle condition categories is not confirmed.
- Pickup dates are unavailable, making some midnight pickup records difficult to validate.
- Observed relationships do not establish causation.

## 7. Conclusion

The analysis shows that traffic density, weather, multiple deliveries, festivals, and order time are associated with differences in food delivery performance.

The overall average delivery time is 26.29 minutes, and approximately 70.16% of orders are completed within 30 minutes.

These findings can help identify operational areas that deserve further investigation and support data-driven delivery management decisions.

---

**Tools Used:** Python, Pandas, PostgreSQL, SQL, Power BI, Streamlit, Scikit-learn.
