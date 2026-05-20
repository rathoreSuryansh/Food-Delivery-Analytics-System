USE food_delivery_analytics;

DELIMITER //

-- ==========================================
-- PROCEDURE 1: Generate Monthly Revenue Reports
-- ==========================================
CREATE PROCEDURE GenerateMonthlyRevenueReport(IN target_month VARCHAR(7))
BEGIN
    -- target_month should be in 'YYYY-MM' format
    SELECT 
        c.city_name,
        COUNT(o.order_id) AS total_orders,
        SUM(o.net_amount) AS total_revenue,
        AVG(o.net_amount) AS avg_order_value
    FROM orders o
    JOIN restaurants r ON o.restaurant_id = r.restaurant_id
    JOIN cities c ON r.city_id = c.city_id
    WHERE DATE_FORMAT(o.order_time, '%Y-%m') = target_month
      AND o.order_status = 'Delivered'
    GROUP BY c.city_name
    ORDER BY total_revenue DESC;
END //

-- ==========================================
-- PROCEDURE 2: Calculate Restaurant Performance Metrics
-- ==========================================
CREATE PROCEDURE CalcRestaurantPerformance(IN target_date DATE)
BEGIN
    -- Delete existing data for the day to allow reruns
    DELETE FROM restaurant_performance_daily WHERE report_date = target_date;
    
    -- Insert aggregated metrics
    INSERT INTO restaurant_performance_daily (restaurant_id, report_date, total_orders, total_revenue, avg_rating, cancellations)
    SELECT 
        o.restaurant_id,
        target_date,
        COUNT(o.order_id) AS total_orders,
        SUM(CASE WHEN o.order_status = 'Delivered' THEN o.net_amount ELSE 0 END) AS total_revenue,
        (SELECT AVG(rating) FROM reviews r WHERE r.restaurant_id = o.restaurant_id AND DATE(r.review_date) = target_date) AS avg_rating,
        SUM(CASE WHEN o.order_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancellations
    FROM orders o
    WHERE DATE(o.order_time) = target_date
    GROUP BY o.restaurant_id;
END //

-- ==========================================
-- PROCEDURE 3: Detect Delayed Delivery Zones
-- ==========================================
CREATE PROCEDURE DetectDelayedZones(IN threshold_minutes INT)
BEGIN
    SELECT 
        c.city_name,
        r.name AS restaurant_name,
        AVG(TIMESTAMPDIFF(MINUTE, o.expected_delivery_time, o.actual_delivery_time)) AS avg_delay
    FROM orders o
    JOIN restaurants r ON o.restaurant_id = r.restaurant_id
    JOIN cities c ON r.city_id = c.city_id
    WHERE o.order_status = 'Delivered' 
      AND o.actual_delivery_time > o.expected_delivery_time
    GROUP BY c.city_name, r.restaurant_id
    HAVING avg_delay > threshold_minutes
    ORDER BY avg_delay DESC;
END //

DELIMITER ;
