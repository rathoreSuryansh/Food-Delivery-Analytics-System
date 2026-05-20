USE food_delivery_analytics;

DELIMITER //

-- ==========================================
-- TRIGGER 1: Auto-update restaurant ratings after new reviews
-- ==========================================
CREATE TRIGGER AfterReviewInsert
AFTER INSERT ON reviews
FOR EACH ROW
BEGIN
    UPDATE restaurants 
    SET rating = (
        SELECT AVG(rating) 
        FROM reviews 
        WHERE restaurant_id = NEW.restaurant_id
    )
    WHERE restaurant_id = NEW.restaurant_id;
END //

-- ==========================================
-- TRIGGER 2: Log cancelled orders automatically
-- ==========================================
CREATE TRIGGER AfterOrderUpdate
AFTER UPDATE ON orders
FOR EACH ROW
BEGIN
    -- Check if status changed to Cancelled
    IF NEW.order_status = 'Cancelled' AND OLD.order_status != 'Cancelled' THEN
        INSERT INTO order_status_logs (order_id, status, updated_at)
        VALUES (NEW.order_id, 'Cancelled', CURRENT_TIMESTAMP);
    END IF;
    
    -- Also log other status changes
    IF NEW.order_status != OLD.order_status THEN
        INSERT INTO order_status_logs (order_id, status, updated_at)
        VALUES (NEW.order_id, NEW.order_status, CURRENT_TIMESTAMP);
    END IF;
END //

-- ==========================================
-- TRIGGER 3: Update customer loyalty tier based on orders
-- ==========================================
CREATE TRIGGER UpdateLoyaltyTier
AFTER INSERT ON orders
FOR EACH ROW
BEGIN
    DECLARE total_spent DECIMAL(10,2);
    
    -- Calculate total spent by this customer including the new order
    SELECT SUM(net_amount) INTO total_spent
    FROM orders
    WHERE customer_id = NEW.customer_id AND order_status = 'Delivered';
    
    -- Update tier based on spending
    IF total_spent > 50000 THEN
        UPDATE customers SET loyalty_tier = 'Platinum' WHERE customer_id = NEW.customer_id;
    ELSEIF total_spent > 20000 THEN
        UPDATE customers SET loyalty_tier = 'Gold' WHERE customer_id = NEW.customer_id;
    ELSEIF total_spent > 5000 THEN
        UPDATE customers SET loyalty_tier = 'Silver' WHERE customer_id = NEW.customer_id;
    END IF;
END //

DELIMITER ;
