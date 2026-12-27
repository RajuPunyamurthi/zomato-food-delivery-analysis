
-- ============================================================
-- PROJECT: ZOMATO FOOD DELIVERY ANALYTICS
-- FILE: 03_analysis_queries.sql
-- DATABASE: zomato_analytics
-- DBMS: PostgreSQL 18
-- TOTAL SECTIONS: 15
--
-- PURPOSE:
-- Perform business analysis on food delivery operations.
--
-- IMPORTANT:
-- Read-only queries. No records are modified or deleted.
-- ============================================================


-- ============================================================
-- SECTION 1: OVERALL DELIVERY PERFORMANCE
-- Business Question:
-- What is the overall delivery performance?
-- ============================================================

SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT id) AS unique_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    ROUND(
        (PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY time_taken_min))::NUMERIC, 2
    ) AS median_delivery_time,
    MIN(time_taken_min) AS minimum_delivery_time,
    MAX(time_taken_min) AS maximum_delivery_time,
    ROUND(STDDEV_POP(time_taken_min), 2) AS delivery_time_stddev
FROM public.zomato_deliveries;


-- ============================================================
-- SECTION 2: DELIVERY PERFORMANCE BY TRAFFIC DENSITY
-- Business Question:
-- How does road traffic density relate to delivery time?
-- ============================================================

SELECT
    COALESCE(road_traffic_density, 'Unknown') AS traffic_density,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY road_traffic_density
ORDER BY avg_delivery_time DESC;


-- ============================================================
-- SECTION 3: DELIVERY PERFORMANCE BY WEATHER
-- Business Question:
-- Which weather conditions have longer delivery times?
-- ============================================================

SELECT
    COALESCE(weather_conditions, 'Unknown') AS weather,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY weather_conditions
ORDER BY avg_delivery_time DESC;


-- ============================================================
-- SECTION 4: DELIVERY PERFORMANCE BY CITY
-- Business Question:
-- Which city has the highest average delivery time?
-- ============================================================

SELECT
    COALESCE(city, 'Unknown') AS city,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY city
ORDER BY avg_delivery_time DESC;


-- ============================================================
-- SECTION 5: DELIVERY PERFORMANCE BY ORDER TYPE
-- Business Question:
-- Which order type has the longest delivery time?
-- ============================================================

SELECT
    type_of_order,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY type_of_order
ORDER BY avg_delivery_time DESC;


-- ============================================================
-- SECTION 6: DELIVERY PERFORMANCE BY VEHICLE TYPE
-- Business Question:
-- Which vehicle type has the lowest average delivery time?
-- ============================================================

SELECT
    type_of_vehicle,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY type_of_vehicle
ORDER BY avg_delivery_time;


-- ============================================================
-- SECTION 7: DELIVERY PERFORMANCE BY VEHICLE CONDITION
-- Business Question:
-- Is delivery time different across vehicle conditions?
-- ============================================================

SELECT
    vehicle_condition,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY vehicle_condition
ORDER BY vehicle_condition;


-- ============================================================
-- SECTION 8: IMPACT OF MULTIPLE DELIVERIES
-- Business Question:
-- How does the number of multiple deliveries relate to time?
-- ============================================================

SELECT
    COALESCE(multiple_deliveries::TEXT, 'Unknown')
        AS multiple_deliveries,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY multiple_deliveries
ORDER BY multiple_deliveries;


-- ============================================================
-- SECTION 9: FESTIVAL VS NON-FESTIVAL ANALYSIS
-- Business Question:
-- How do delivery times differ during festivals?
-- ============================================================

SELECT
    COALESCE(festival, 'Unknown') AS festival_status,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY festival
ORDER BY avg_delivery_time DESC;


-- ============================================================
-- SECTION 10: HOURLY ORDER AND DELIVERY ANALYSIS
-- Business Question:
-- During which hours are orders placed and how long
-- do deliveries take?
-- ============================================================

SELECT
    EXTRACT(HOUR FROM time_ordered)::INTEGER AS order_hour,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
WHERE time_ordered IS NOT NULL
GROUP BY EXTRACT(HOUR FROM time_ordered)
ORDER BY order_hour;


-- ============================================================
-- SECTION 11: DAY-WISE DELIVERY PERFORMANCE
-- Business Question:
-- Which day of the week has the highest average delivery time?
-- ============================================================

SELECT
    EXTRACT(DOW FROM order_date)::INTEGER AS day_number,
    TO_CHAR(order_date, 'FMDay') AS day_name,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time
FROM public.zomato_deliveries
GROUP BY
    EXTRACT(DOW FROM order_date),
    TO_CHAR(order_date, 'FMDay')
ORDER BY day_number;


-- ============================================================
-- SECTION 12: MONTHLY DELIVERY TRENDS
-- Business Question:
-- How does delivery performance change month by month?
-- ============================================================

SELECT
    TO_CHAR(order_date, 'YYYY-MM') AS order_month,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
GROUP BY TO_CHAR(order_date, 'YYYY-MM')
ORDER BY order_month;


-- ============================================================
-- SECTION 13: DELIVERY PERSON RATINGS ANALYSIS
-- Business Question:
-- How do delivery person ratings relate to delivery time?
-- ============================================================

SELECT
    delivery_person_ratings AS delivery_rating,
    COUNT(*) AS total_orders,
    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time,
    MIN(time_taken_min) AS min_delivery_time,
    MAX(time_taken_min) AS max_delivery_time
FROM public.zomato_deliveries
WHERE delivery_person_ratings IS NOT NULL
GROUP BY delivery_person_ratings
ORDER BY delivery_rating DESC;


-- ============================================================
-- SECTION 14: PICKUP DELAY ANALYSIS
-- Business Question:
-- What is the time difference between order placement
-- and pickup?
--
-- NOTE:
-- Records where pickup time is earlier than order time
-- are excluded from the average because midnight pickup
-- values may represent a placeholder or midnight crossing.
-- The dataset does not provide a separate pickup date.
-- ============================================================

SELECT
    COUNT(*) FILTER (
        WHERE time_ordered IS NOT NULL
          AND time_order_picked IS NOT NULL
    ) AS records_with_both_times,

    COUNT(*) FILTER (
        WHERE time_ordered IS NOT NULL
          AND time_order_picked IS NOT NULL
          AND time_order_picked < time_ordered
    ) AS earlier_pickup_time_records,

    COUNT(*) FILTER (
        WHERE time_ordered IS NOT NULL
          AND time_order_picked IS NOT NULL
          AND time_order_picked >= time_ordered
    ) AS valid_same_day_time_records,

    ROUND(
        AVG(
            EXTRACT(
                EPOCH FROM (time_order_picked - time_ordered)
            ) / 60.0
        ) FILTER (
            WHERE time_ordered IS NOT NULL
              AND time_order_picked IS NOT NULL
              AND time_order_picked >= time_ordered
        )::NUMERIC,
        2
    ) AS avg_pickup_delay_minutes

FROM public.zomato_deliveries;



-- ============================================================
-- SECTION 15: DELIVERY TIME DISTRIBUTION ANALYSIS
-- Business Question:
-- How are orders distributed across delivery-time groups?
-- ============================================================

SELECT
    delivery_time_group,
    COUNT(*) AS total_orders,

    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (),
        2
    ) AS order_percentage,

    ROUND(AVG(time_taken_min), 2) AS avg_delivery_time

FROM (
    SELECT
        time_taken_min,

        CASE
            WHEN time_taken_min <= 20
                THEN 'Up to 20 minutes'

            WHEN time_taken_min <= 30
                THEN '21-30 minutes'

            WHEN time_taken_min <= 40
                THEN '31-40 minutes'

            ELSE 'Above 40 minutes'
        END AS delivery_time_group,

        CASE
            WHEN time_taken_min <= 20 THEN 1
            WHEN time_taken_min <= 30 THEN 2
            WHEN time_taken_min <= 40 THEN 3
            ELSE 4
        END AS group_order

    FROM public.zomato_deliveries

) AS delivery_groups

GROUP BY
    delivery_time_group,
    group_order

ORDER BY group_order;


-- ============================================================
-- END OF SQL BUSINESS ANALYSIS
-- TOTAL SECTIONS: 15
-- ============================================================
