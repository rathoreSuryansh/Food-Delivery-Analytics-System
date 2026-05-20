USE food_delivery_analytics;

-- ==========================================
-- 1. REVENUE ANALYTICS
-- ==========================================

-- Monthly GMV (Gross Merchandise Value) & Revenue Growth
WITH MonthlyRevenue AS (
    SELECT 
        DATE_FORMAT(order_time, '%Y-%m') AS order_month,
        SUM(total_amount) AS gmv,
        SUM(net_amount) AS net_revenue
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY order_month
)
SELECT 
    order_month,
    gmv,
    net_revenue,
    LAG(net_revenue) OVER(ORDER BY order_month) AS prev_month_revenue,
    (net_revenue - LAG(net_revenue) OVER(ORDER BY order_month)) / LAG(net_revenue) OVER(ORDER BY order_month) * 100 AS mom_growth_pct
FROM MonthlyRevenue;

-- City-wise Revenue & Ranking
SELECT 
    c.city_name,
    SUM(o.net_amount) AS total_revenue,
    RANK() OVER(ORDER BY SUM(o.net_amount) DESC) AS revenue_rank
FROM orders o
JOIN restaurants r ON o.restaurant_id = r.restaurant_id
JOIN cities c ON r.city_id = c.city_id
WHERE o.order_status = 'Delivered'
GROUP BY c.city_name;

-- ==========================================
-- 2. CUSTOMER ANALYTICS
-- ==========================================

-- Customer Segmentation (RFM - Recency, Frequency, Monetary)
WITH CustomerRFM AS (
    SELECT 
        customer_id,
        MAX(order_time) AS last_order_date,
        COUNT(order_id) AS order_frequency,
        SUM(net_amount) AS total_spent
    FROM orders
    WHERE order_status = 'Delivered'
    GROUP BY customer_id
)
SELECT 
    customer_id,
    DATEDIFF(CURRENT_DATE, last_order_date) AS recency_days,
    order_frequency,
    total_spent,
    NTILE(4) OVER(ORDER BY total_spent DESC) AS monetary_quartile,
    CASE 
        WHEN DATEDIFF(CURRENT_DATE, last_order_date) > 90 THEN 'Churn Risk'
        WHEN order_frequency >= 10 THEN 'Loyal'
        ELSE 'Regular'
    END AS customer_segment
FROM CustomerRFM;

-- ==========================================
-- 3. DELIVERY ANALYTICS
-- ==========================================

-- Average Delivery Delay and Rider Efficiency
WITH DeliveryStats AS (
    SELECT 
        partner_id,
        COUNT(order_id) AS total_deliveries,
        AVG(TIMESTAMPDIFF(MINUTE, expected_delivery_time, actual_delivery_time)) AS avg_delay_minutes
    FROM orders
    WHERE order_status = 'Delivered' AND partner_id IS NOT NULL
    GROUP BY partner_id
)
SELECT 
    dp.first_name,
    dp.last_name,
    ds.total_deliveries,
    ds.avg_delay_minutes,
    RANK() OVER(ORDER BY ds.avg_delay_minutes ASC) AS efficiency_rank
FROM DeliveryStats ds
JOIN delivery_partners dp ON ds.partner_id = dp.partner_id
WHERE ds.total_deliveries > 20;

-- ==========================================
-- 4. RESTAURANT ANALYTICS
-- ==========================================

-- Underperforming Restaurants (High Cancellation Rates)
WITH RestaurantPerformance AS (
    SELECT 
        restaurant_id,
        COUNT(order_id) AS total_orders,
        SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled_orders
    FROM orders
    GROUP BY restaurant_id
)
SELECT 
    r.name,
    rp.total_orders,
    rp.cancelled_orders,
    (rp.cancelled_orders / rp.total_orders) * 100 AS cancellation_rate
FROM RestaurantPerformance rp
JOIN restaurants r ON rp.restaurant_id = r.restaurant_id
WHERE rp.total_orders > 50
ORDER BY cancellation_rate DESC
LIMIT 10;

-- ==========================================
-- 5. MARKETING ANALYTICS
-- ==========================================

-- Coupon Effectiveness
SELECT 
    c.code,
    c.discount_pct,
    COUNT(o.order_id) AS times_used,
    SUM(o.discount_amount) AS total_discount_given,
    SUM(o.net_amount) AS revenue_generated
FROM orders o
JOIN coupons c ON o.coupon_id = c.coupon_id
GROUP BY c.code, c.discount_pct
ORDER BY times_used DESC;

-- ==========================================
-- 6. FRAUD DETECTION ANALYTICS
-- ==========================================

-- Detecting Suspicious Cancellations (Users who cancel >30% of orders)
WITH UserCancellations AS (
    SELECT 
        customer_id,
        COUNT(order_id) AS total_orders,
        SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) AS cancelled_orders
    FROM orders
    GROUP BY customer_id
)
SELECT 
    customer_id,
    total_orders,
    cancelled_orders,
    (cancelled_orders / total_orders) * 100 AS cancel_pct
FROM UserCancellations
WHERE total_orders > 10 AND (cancelled_orders / total_orders) > 0.3;

-- Fake Review Patterns (Multiple 5-star reviews on same day for same restaurant)
SELECT 
    restaurant_id,
    DATE(review_date) AS review_day,
    COUNT(review_id) AS five_star_count
FROM reviews
WHERE rating = 5
GROUP BY restaurant_id, DATE(review_date)
HAVING five_star_count > 10
ORDER BY five_star_count DESC;
