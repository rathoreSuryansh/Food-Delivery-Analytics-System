import pandas as pd
from sqlalchemy import create_engine
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Replace with your actual MySQL credentials
DB_USER = 'root'
DB_PASSWORD = 'Suryansh@422'
DB_HOST = 'localhost'
DB_NAME = 'food_delivery_analytics'

import urllib.parse

def get_engine():
    encoded_password = urllib.parse.quote_plus(DB_PASSWORD)
    # Use PyMySQL driver
    engine = create_engine(f"mysql+pymysql://{DB_USER}:{encoded_password}@{DB_HOST}/{DB_NAME}")
    return engine

def load_table(df, table_name, engine, if_exists='append'):
    """
    Loads a Pandas DataFrame into a MySQL table.
    """
    try:
        logging.info(f"Loading {len(df)} rows into {table_name}...")
        df.to_sql(name=table_name, con=engine, if_exists=if_exists, index=False, chunksize=10000)
        logging.info(f"✅ Successfully loaded {table_name}.")
    except Exception as e:
        logging.error(f"❌ Error loading {table_name}: {e}")

if __name__ == "__main__":
    engine = get_engine()
    DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "datasets")
    
    # Define loading order to respect Foreign Key constraints
    load_order = [
        ('cities.csv', 'cities'),
        ('customers.csv', 'customers'),
        ('restaurants.csv', 'restaurants'),
        ('menu_items.csv', 'menu_items'),
        ('delivery_partners.csv', 'delivery_partners'),
        ('coupons.csv', 'coupons'),
        ('orders.csv', 'orders'),
        ('order_items.csv', 'order_items'),
        ('payments.csv', 'payments'),
        ('reviews.csv', 'reviews')
    ]
    
    for file_name, table_name in load_order:
        file_path = os.path.join(DATA_DIR, file_name)
        if os.path.exists(file_path):
            df = pd.read_csv(file_path)
            # Crucial: convert NaN to None so it inserts as NULL in MySQL
            df = df.where(pd.notnull(df), None)
            # Ensure no duplicates based on primary keys or unique columns (like coupon code)
            df = df.drop_duplicates()
            if table_name == 'coupons':
                df = df.drop_duplicates(subset=['code'])
            load_table(df, table_name, engine)
        else:
            logging.warning(f"⚠️ File {file_path} not found. Skipping {table_name}.")
