USE quick_commerce_db;
LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/india_quick_commerce_orders.csv'
IGNORE INTO TABLE india_quick_commerce_orders
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;
SELECT COUNT(*) FROM india_quick_commerce_orders;
SELECT * FROM india_quick_commerce_orders LIMIT 5;
DESCRIBE india_quick_commerce_orders;
SELECT COUNT(*) AS total_rows, COUNT(DISTINCT order_id) AS unique_orders FROM india_quick_commerce_orders;
SELECT
    MIN(order_date) AS min_date,
    MAX(order_date) AS max_date,
    COUNT(DISTINCT city) AS total_cities,
    COUNT(DISTINCT store_id) AS total_stores
FROM india_quick_commerce_orders;
SELECT
    city,
    COUNT(*) AS total_orders,
    COUNT(DISTINCT store_id) AS stores_in_city
FROM india_quick_commerce_orders
GROUP BY city
ORDER BY total_orders DESC;
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'quick_commerce_db'
  AND table_name = 'india_quick_commerce_orders';
  SELECT GROUP_CONCAT(column_name ORDER BY ordinal_position SEPARATOR ', ') AS all_columns
FROM information_schema.columns
WHERE table_schema = 'quick_commerce_db'
  AND table_name = 'india_quick_commerce_orders';
  SELECT
    SUM(order_id IS NULL OR order_id = '') AS null_order_id,
    SUM(city IS NULL OR city = '') AS null_city,
    SUM(store_id IS NULL OR store_id = '') AS null_store_id,
    SUM(customer_id IS NULL OR customer_id = '') AS null_customer_id,
    SUM(rider_id IS NULL OR rider_id = '') AS null_rider_id,
    SUM(order_status IS NULL OR order_status = '') AS null_order_status,
    SUM(actual_delivery_minutes IS NULL) AS null_actual_delivery_mins,
    SUM(customer_rating IS NULL) AS null_rating,
    SUM(cancel_reason IS NULL OR cancel_reason = '') AS null_cancel_reason,
    SUM(complaint_type IS NULL OR complaint_type = '') AS null_complaint_type
FROM india_quick_commerce_orders;
SELECT
    MIN(items_count) AS min_items,
    MIN(item_total) AS min_item_total,
    MIN(total_paid) AS min_total_paid,
    MIN(distance_km) AS min_distance,
    MIN(promised_minutes) AS min_promised,
    MIN(actual_delivery_minutes) AS min_actual_delivery,
    MAX(actual_delivery_minutes) AS max_actual_delivery,
    MIN(customer_rating) AS min_rating,
    MAX(customer_rating) AS max_rating
FROM india_quick_commerce_orders;