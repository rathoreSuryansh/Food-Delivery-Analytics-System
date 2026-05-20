import pandas as pd
from sqlalchemy import create_engine
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Database connection
DB_USER = 'root'
DB_PASSWORD = 'Suryansh@422'
DB_HOST = 'localhost'
DB_NAME = 'food_delivery_analytics'

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "powerbi", "export")
os.makedirs(OUT_DIR, exist_ok=True)

import urllib.parse

def get_engine():
    encoded_password = urllib.parse.quote_plus(DB_PASSWORD)
    return create_engine(f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_NAME}")

def export_query_to_csv(query, filename, engine):
    try:
        logging.info(f"Executing query for {filename}...")
        df = pd.read_sql(query, con=engine)
        filepath = os.path.join(OUT_DIR, filename)
        df.to_csv(filepath, index=False)
        logging.info(f"✅ Exported {len(df)} rows to {filepath}")
    except Exception as e:
        logging.error(f"❌ Error exporting {filename}: {e}")

if __name__ == "__main__":
    engine = get_engine()
    
    # 1. Executive Overview Data
    exec_query = """
    SELECT 
        DATE(order_time) as order_date,
        COUNT(order_id) as total_orders,
        SUM(net_amount) as total_revenue,
        SUM(CASE WHEN order_status = 'Cancelled' THEN 1 ELSE 0 END) / COUNT(order_id) as cancellation_rate
    FROM orders
    GROUP BY DATE(order_time)
    """
    export_query_to_csv(exec_query, "executive_overview.csv", engine)

    # 2. Customer Cohorts
    cohort_query = """
    SELECT 
        o.customer_id,
        c.loyalty_tier,
        COUNT(o.order_id) as lifetime_orders,
        SUM(o.net_amount) as lifetime_value,
        MAX(o.order_time) as last_order_date
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_status = 'Delivered'
    GROUP BY o.customer_id, c.loyalty_tier
    """
    export_query_to_csv(cohort_query, "customer_cohorts.csv", engine)

    # 3. Restaurant Performance
    rest_query = """
    SELECT 
        r.restaurant_id,
        r.name,
        r.cuisine_type,
        c.city_name,
        r.rating,
        COUNT(o.order_id) as total_orders,
        SUM(o.net_amount) as total_revenue
    FROM restaurants r
    JOIN cities c ON r.city_id = c.city_id
    LEFT JOIN orders o ON r.restaurant_id = o.restaurant_id AND o.order_status = 'Delivered'
    GROUP BY r.restaurant_id, r.name, r.cuisine_type, c.city_name, r.rating
    """
    export_query_to_csv(rest_query, "restaurant_performance.csv", engine)

    # 4. Delivery Operations
    deliv_query = """
    SELECT 
        c.city_name,
        DATE(o.order_time) as order_date,
        AVG(TIMESTAMPDIFF(MINUTE, o.expected_delivery_time, o.actual_delivery_time)) as avg_delay_minutes
    FROM orders o
    JOIN restaurants r ON o.restaurant_id = r.restaurant_id
    JOIN cities c ON r.city_id = c.city_id
    WHERE o.order_status = 'Delivered' AND o.actual_delivery_time IS NOT NULL
    GROUP BY c.city_name, DATE(o.order_time)
    """
    export_query_to_csv(deliv_query, "delivery_delays.csv", engine)

    # 5. Fraud Analysis
    fraud_query = """
    SELECT 
        o.order_id,
        o.customer_id,
        o.restaurant_id,
        o.order_status,
        p.payment_status,
        o.order_time
    FROM orders o
    JOIN payments p ON o.order_id = p.order_id
    WHERE o.order_status = 'Cancelled' AND p.payment_status = 'Refunded'
    """
    export_query_to_csv(fraud_query, "fraud_analysis.csv", engine)
    
    logging.info("🎉 All Power BI extracts generated successfully!")
