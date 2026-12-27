
-- ============================================================
-- PROJECT: ZOMATO FOOD DELIVERY ANALYTICS
-- FILE: 01_create_table.sql
-- DATABASE: PostgreSQL 18
-- PURPOSE: Create the cleaned Zomato dataset table
-- ============================================================

CREATE TABLE IF NOT EXISTS public.zomato_deliveries (

    id VARCHAR(20),

    delivery_person_id VARCHAR(30),

    delivery_person_age NUMERIC(4,1),

    delivery_person_ratings NUMERIC(2,1),

    restaurant_latitude DOUBLE PRECISION,

    restaurant_longitude DOUBLE PRECISION,

    delivery_location_latitude DOUBLE PRECISION,

    delivery_location_longitude DOUBLE PRECISION,

    order_date DATE,

    time_ordered TIME,

    time_order_picked TIME,

    weather_conditions VARCHAR(50),

    road_traffic_density VARCHAR(30),

    vehicle_condition INTEGER,

    type_of_order VARCHAR(30),

    type_of_vehicle VARCHAR(50),

    multiple_deliveries NUMERIC(3,1),

    festival VARCHAR(10),

    city VARCHAR(30),

    time_taken_min INTEGER

);

-- Verify table creation
SELECT *
FROM public.zomato_deliveries
LIMIT 5;
