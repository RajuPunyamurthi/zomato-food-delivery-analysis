
-- ============================================================
-- PROJECT: ZOMATO FOOD DELIVERY ANALYTICS
-- FILE: 02_data_checks.sql
-- DATABASE: PostgreSQL 18
-- TABLE: public.zomato_deliveries
-- PURPOSE: Data quality validation
-- ============================================================


-- 1. CHECK TOTAL NUMBER OF RECORDS

SELECT
    COUNT(*) AS total_records
FROM public.zomato_deliveries;


-- 2. CHECK TABLE STRUCTURE

SELECT
    column_name,
    data_type
FROM information_schema.columns
WHERE table_schema = 'public'
  AND table_name = 'zomato_deliveries'
ORDER BY ordinal_position;


-- 3. CHECK MISSING VALUES IN ALL COLUMNS

SELECT 'id' AS column_name, COUNT(*) AS missing_values
FROM public.zomato_deliveries WHERE id IS NULL

UNION ALL

SELECT 'delivery_person_id', COUNT(*)
FROM public.zomato_deliveries WHERE delivery_person_id IS NULL

UNION ALL

SELECT 'delivery_person_age', COUNT(*)
FROM public.zomato_deliveries WHERE delivery_person_age IS NULL

UNION ALL

SELECT 'delivery_person_ratings', COUNT(*)
FROM public.zomato_deliveries WHERE delivery_person_ratings IS NULL

UNION ALL

SELECT 'restaurant_latitude', COUNT(*)
FROM public.zomato_deliveries WHERE restaurant_latitude IS NULL

UNION ALL

SELECT 'restaurant_longitude', COUNT(*)
FROM public.zomato_deliveries WHERE restaurant_longitude IS NULL

UNION ALL

SELECT 'delivery_location_latitude', COUNT(*)
FROM public.zomato_deliveries WHERE delivery_location_latitude IS NULL

UNION ALL

SELECT 'delivery_location_longitude', COUNT(*)
FROM public.zomato_deliveries WHERE delivery_location_longitude IS NULL

UNION ALL

SELECT 'order_date', COUNT(*)
FROM public.zomato_deliveries WHERE order_date IS NULL

UNION ALL

SELECT 'time_ordered', COUNT(*)
FROM public.zomato_deliveries WHERE time_ordered IS NULL

UNION ALL

SELECT 'time_order_picked', COUNT(*)
FROM public.zomato_deliveries WHERE time_order_picked IS NULL

UNION ALL

SELECT 'weather_conditions', COUNT(*)
FROM public.zomato_deliveries WHERE weather_conditions IS NULL

UNION ALL

SELECT 'road_traffic_density', COUNT(*)
FROM public.zomato_deliveries WHERE road_traffic_density IS NULL

UNION ALL

SELECT 'vehicle_condition', COUNT(*)
FROM public.zomato_deliveries WHERE vehicle_condition IS NULL

UNION ALL

SELECT 'type_of_order', COUNT(*)
FROM public.zomato_deliveries WHERE type_of_order IS NULL

UNION ALL

SELECT 'type_of_vehicle', COUNT(*)
FROM public.zomato_deliveries WHERE type_of_vehicle IS NULL

UNION ALL

SELECT 'multiple_deliveries', COUNT(*)
FROM public.zomato_deliveries WHERE multiple_deliveries IS NULL

UNION ALL

SELECT 'festival', COUNT(*)
FROM public.zomato_deliveries WHERE festival IS NULL

UNION ALL

SELECT 'city', COUNT(*)
FROM public.zomato_deliveries WHERE city IS NULL

UNION ALL

SELECT 'time_taken_min', COUNT(*)
FROM public.zomato_deliveries WHERE time_taken_min IS NULL;


-- 4. CHECK DUPLICATE ORDER IDs

SELECT
    id,
    COUNT(*) AS duplicate_count
FROM public.zomato_deliveries
GROUP BY id
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;


-- 5. CHECK COMPLETE DUPLICATE RECORDS

SELECT
    COUNT(*) AS duplicate_groups,
    COALESCE(SUM(record_count - 1), 0) AS extra_duplicate_rows
FROM (
    SELECT COUNT(*) AS record_count
    FROM public.zomato_deliveries
    GROUP BY
        id,
        delivery_person_id,
        delivery_person_age,
        delivery_person_ratings,
        restaurant_latitude,
        restaurant_longitude,
        delivery_location_latitude,
        delivery_location_longitude,
        order_date,
        time_ordered,
        time_order_picked,
        weather_conditions,
        road_traffic_density,
        vehicle_condition,
        type_of_order,
        type_of_vehicle,
        multiple_deliveries,
        festival,
        city,
        time_taken_min
    HAVING COUNT(*) > 1
) AS duplicates;


-- 6. CHECK INVALID DELIVERY TIMES

SELECT *
FROM public.zomato_deliveries
WHERE time_taken_min <= 0
   OR time_taken_min > 120
ORDER BY time_taken_min;


-- 7. CHECK INVALID DELIVERY PERSON AGE

SELECT *
FROM public.zomato_deliveries
WHERE delivery_person_age < 18
   OR delivery_person_age > 70
ORDER BY delivery_person_age;


-- 8. CHECK INVALID DELIVERY PERSON RATINGS

SELECT *
FROM public.zomato_deliveries
WHERE delivery_person_ratings < 1
   OR delivery_person_ratings > 5
ORDER BY delivery_person_ratings;


-- 9. CHECK VEHICLE CONDITION VALUES

SELECT
    vehicle_condition,
    COUNT(*) AS total_records
FROM public.zomato_deliveries
GROUP BY vehicle_condition
ORDER BY vehicle_condition;


-- 10. CHECK MULTIPLE DELIVERY VALUES

SELECT
    multiple_deliveries,
    COUNT(*) AS total_records
FROM public.zomato_deliveries
GROUP BY multiple_deliveries
ORDER BY multiple_deliveries;


-- 11. CHECK CATEGORICAL VALUES

SELECT DISTINCT weather_conditions
FROM public.zomato_deliveries
ORDER BY weather_conditions;

SELECT DISTINCT road_traffic_density
FROM public.zomato_deliveries
ORDER BY road_traffic_density;

SELECT DISTINCT type_of_order
FROM public.zomato_deliveries
ORDER BY type_of_order;

SELECT DISTINCT type_of_vehicle
FROM public.zomato_deliveries
ORDER BY type_of_vehicle;

SELECT DISTINCT festival
FROM public.zomato_deliveries
ORDER BY festival;

SELECT DISTINCT city
FROM public.zomato_deliveries
ORDER BY city;


-- 12. CHECK GEOGRAPHICAL COORDINATE RANGES

SELECT *
FROM public.zomato_deliveries
WHERE restaurant_latitude NOT BETWEEN -90 AND 90
   OR restaurant_longitude NOT BETWEEN -180 AND 180
   OR delivery_location_latitude NOT BETWEEN -90 AND 90
   OR delivery_location_longitude NOT BETWEEN -180 AND 180;


-- 13. CHECK ORDER DATE RANGE

SELECT
    MIN(order_date) AS first_order_date,
    MAX(order_date) AS last_order_date,
    COUNT(DISTINCT order_date) AS unique_order_dates
FROM public.zomato_deliveries;


-- 14. CHECK DELIVERY TIME DISTRIBUTION

SELECT
    MIN(time_taken_min) AS minimum_delivery_time,
    MAX(time_taken_min) AS maximum_delivery_time,
    ROUND(AVG(time_taken_min), 2) AS average_delivery_time,
    PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY time_taken_min) AS median_delivery_time
FROM public.zomato_deliveries;


-- 15. FINAL DATA QUALITY SUMMARY

SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT id) AS unique_order_ids,
    COUNT(*) - COUNT(DISTINCT id) AS repeated_order_id_rows,
    COUNT(*) FILTER (
        WHERE time_taken_min IS NULL
    ) AS missing_delivery_times,
    COUNT(*) FILTER (
        WHERE time_taken_min <= 0
    ) AS non_positive_delivery_times
FROM public.zomato_deliveries;



-- ============================================================
-- 16. PICKUP TIME CONSISTENCY CHECK
-- ============================================================

-- Count records where pickup time is earlier than order time.

SELECT
    COUNT(*) AS pickup_before_order_count
FROM public.zomato_deliveries
WHERE time_ordered IS NOT NULL
  AND time_order_picked IS NOT NULL
  AND time_order_picked < time_ordered;


-- Count records where pickup time is exactly midnight.

SELECT
    COUNT(*) AS midnight_pickup_count
FROM public.zomato_deliveries
WHERE time_order_picked = '00:00:00';


-- Check whether earlier pickup times are midnight records.

SELECT
    COUNT(*) AS earlier_time_with_midnight_pickup
FROM public.zomato_deliveries
WHERE time_ordered IS NOT NULL
  AND time_order_picked = '00:00:00'
  AND time_order_picked < time_ordered;