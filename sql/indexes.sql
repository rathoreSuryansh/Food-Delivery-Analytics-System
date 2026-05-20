USE food_delivery_analytics;

-- Core Indexes for Orders table (frequent joins and filtering)
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
CREATE INDEX idx_orders_restaurant_id ON orders(restaurant_id);
CREATE INDEX idx_orders_partner_id ON orders(partner_id);
CREATE INDEX idx_orders_order_time ON orders(order_time);
CREATE INDEX idx_orders_status ON orders(order_status);

-- Indexes for Reviews
CREATE INDEX idx_reviews_restaurant_id ON reviews(restaurant_id);
CREATE INDEX idx_reviews_customer_id ON reviews(customer_id);

-- Indexes for Menu Items
CREATE INDEX idx_menu_restaurant_id ON menu_items(restaurant_id);

-- Indexes for Payments
CREATE INDEX idx_payments_order_id ON payments(order_id);

-- Indexes for Advanced Tables
CREATE INDEX idx_status_logs_order_id ON order_status_logs(order_id);
CREATE INDEX idx_perf_daily_restaurant_id ON restaurant_performance_daily(restaurant_id);
CREATE INDEX idx_fraud_customer_id ON fraud_detection_flags(customer_id);
CREATE INDEX idx_sessions_customer_id ON customer_sessions(customer_id);
