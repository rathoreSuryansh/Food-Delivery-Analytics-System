import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

fake = Faker('en_IN') # Using Indian locale since user mentioned Zomato
Faker.seed(42)
np.random.seed(42)

# ==========================================
# CONFIGURATION
# ==========================================
NUM_CUSTOMERS = 20000
NUM_RESTAURANTS = 1000
NUM_ORDERS = 100000
NUM_PARTNERS = 5000
NUM_CITIES = 50
NUM_COUPONS = 100

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "datasets")
os.makedirs(OUT_DIR, exist_ok=True)

print("🚀 Starting synthetic data generation for Food Delivery Analytics...")

# ==========================================
# 1. GENERATE CITIES
# ==========================================
cities_data = []
for i in range(1, NUM_CITIES + 1):
    tier = np.random.choice(['Tier 1', 'Tier 2', 'Tier 3'], p=[0.2, 0.5, 0.3])
    cities_data.append({
        'city_id': i,
        'city_name': fake.city(),
        'state': fake.state(),
        'tier': tier
    })
df_cities = pd.DataFrame(cities_data)
df_cities.to_csv(f"{OUT_DIR}/cities.csv", index=False)
print(f"✅ Generated {NUM_CITIES} cities.")

# ==========================================
# 2. GENERATE CUSTOMERS
# ==========================================
customers_data = []
for i in range(1, NUM_CUSTOMERS + 1):
    reg_date = fake.date_between(start_date='-3y', end_date='today')
    loyalty = np.random.choice(['Bronze', 'Silver', 'Gold', 'Platinum'], p=[0.5, 0.3, 0.15, 0.05])
    customers_data.append({
        'customer_id': i,
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'email': fake.unique.email(),
        'phone': fake.unique.phone_number()[:15],
        'registration_date': reg_date,
        'loyalty_tier': loyalty,
        'city_id': random.randint(1, NUM_CITIES)
    })
df_customers = pd.DataFrame(customers_data)
df_customers.to_csv(f"{OUT_DIR}/customers.csv", index=False)
print(f"✅ Generated {NUM_CUSTOMERS} customers.")

# ==========================================
# 3. GENERATE RESTAURANTS & MENU ITEMS
# ==========================================
cuisines = ['North Indian', 'South Indian', 'Chinese', 'Fast Food', 'Italian', 'Desserts', 'Beverages', 'Healthy Food']
restaurants_data = []
menu_data = []
menu_item_id = 1

for i in range(1, NUM_RESTAURANTS + 1):
    joined = fake.date_between(start_date='-4y', end_date='today')
    restaurants_data.append({
        'restaurant_id': i,
        'name': fake.company() + " Restaurant",
        'cuisine_type': random.choice(cuisines),
        'city_id': random.randint(1, NUM_CITIES),
        'rating': round(random.uniform(2.5, 5.0), 1),
        'is_active': np.random.choice([True, False], p=[0.9, 0.1]),
        'joined_date': joined
    })
    
    # Generate 10-30 menu items per restaurant
    num_items = random.randint(10, 30)
    for _ in range(num_items):
        menu_data.append({
            'item_id': menu_item_id,
            'restaurant_id': i,
            'item_name': fake.word().capitalize() + " " + random.choice(['Combo', 'Special', 'Regular', 'Large']),
            'category': random.choice(['Starter', 'Main Course', 'Dessert', 'Beverage']),
            'price': round(random.uniform(50, 800), 2),
            'is_available': np.random.choice([True, False], p=[0.85, 0.15])
        })
        menu_item_id += 1

df_restaurants = pd.DataFrame(restaurants_data)
df_restaurants.to_csv(f"{OUT_DIR}/restaurants.csv", index=False)
df_menu = pd.DataFrame(menu_data)
df_menu.to_csv(f"{OUT_DIR}/menu_items.csv", index=False)
print(f"✅ Generated {NUM_RESTAURANTS} restaurants and {len(menu_data)} menu items.")

# ==========================================
# 4. GENERATE DELIVERY PARTNERS
# ==========================================
partners_data = []
for i in range(1, NUM_PARTNERS + 1):
    joined = fake.date_between(start_date='-2y', end_date='today')
    partners_data.append({
        'partner_id': i,
        'first_name': fake.first_name(),
        'last_name': fake.last_name(),
        'phone': fake.unique.phone_number()[:15],
        'city_id': random.randint(1, NUM_CITIES),
        'vehicle_type': np.random.choice(['Bike', 'Scooter', 'Bicycle'], p=[0.6, 0.35, 0.05]),
        'rating': round(random.uniform(3.0, 5.0), 1),
        'joined_date': joined
    })
df_partners = pd.DataFrame(partners_data)
df_partners.to_csv(f"{OUT_DIR}/delivery_partners.csv", index=False)
print(f"✅ Generated {NUM_PARTNERS} delivery partners.")

# ==========================================
# 5. GENERATE COUPONS
# ==========================================
coupons_data = []
for i in range(1, NUM_COUPONS + 1):
    coupons_data.append({
        'coupon_id': i,
        'code': f"SAVE{random.randint(1000, 9999)}",
        'discount_pct': round(random.uniform(5, 30), 2),
        'max_discount_amt': round(random.uniform(50, 200), 2),
        'valid_from': fake.date_between(start_date='-1y', end_date='today'),
        'valid_until': fake.date_between(start_date='today', end_date='+1y'),
        'is_active': True
    })
df_coupons = pd.DataFrame(coupons_data)
df_coupons.to_csv(f"{OUT_DIR}/coupons.csv", index=False)
print(f"✅ Generated {NUM_COUPONS} coupons.")

# ==========================================
# 6. GENERATE ORDERS, ITEMS, PAYMENTS, REVIEWS
# ==========================================
# Simulating peak traffic and surges:
# Higher probability of orders on weekends and during 7 PM - 10 PM
orders_data = []
order_items_data = []
payments_data = []
reviews_data = []

order_item_id_counter = 1

start_dt = datetime.now() - timedelta(days=365)
end_dt = datetime.now()

def generate_order_time():
    dt = fake.date_time_between(start_date=start_dt, end_date=end_dt)
    # Surge logic: 30% chance to force time into dinner peak (19:00 - 22:00)
    if random.random() < 0.3:
        dt = dt.replace(hour=random.randint(19, 22))
    # Weekend surge logic: 20% chance to shift to weekend
    if random.random() < 0.2 and dt.weekday() < 5:
        days_to_add = random.randint(5, 6) - dt.weekday()
        dt += timedelta(days=days_to_add)
        if dt > end_dt: dt = end_dt
    return dt

for i in range(1, NUM_ORDERS + 1):
    if i % 10000 == 0: print(f"Processing order {i}...")
    
    order_time = generate_order_time()
    
    # Simulating delays and cancellations
    # 5% cancellation rate
    is_cancelled = random.random() < 0.05
    status = 'Cancelled' if is_cancelled else 'Delivered'
    
    # 15% delayed deliveries
    is_delayed = not is_cancelled and random.random() < 0.15
    
    prep_time = timedelta(minutes=random.randint(10, 30))
    transit_time = timedelta(minutes=random.randint(15, 45))
    if is_delayed:
        transit_time += timedelta(minutes=random.randint(20, 60))
        
    expected_delivery = order_time + prep_time + timedelta(minutes=30)
    actual_delivery = None if is_cancelled else (order_time + prep_time + transit_time)
    
    customer_id = random.randint(1, NUM_CUSTOMERS)
    restaurant_id = random.randint(1, NUM_RESTAURANTS)
    
    # Get random items for this restaurant
    rest_items = df_menu[df_menu['restaurant_id'] == restaurant_id]
    num_order_items = random.randint(1, 5)
    
    order_total = 0
    if not rest_items.empty:
        sampled_items = rest_items.sample(n=min(num_order_items, len(rest_items)), replace=True)
        for _, item in sampled_items.iterrows():
            qty = random.randint(1, 4)
            line_total = item['price'] * qty
            order_total += line_total
            order_items_data.append({
                'order_item_id': order_item_id_counter,
                'order_id': i,
                'item_id': item['item_id'],
                'quantity': qty,
                'unit_price': item['price'],
                'total_price': round(line_total, 2)
            })
            order_item_id_counter += 1
            
    discount = 0
    coupon_id = None
    if random.random() < 0.3: # 30% chance to use coupon
        coupon = df_coupons.sample(1).iloc[0]
        coupon_id = coupon['coupon_id']
        discount = min((order_total * coupon['discount_pct'] / 100), coupon['max_discount_amt'])
        
    delivery_fee = round(random.uniform(20, 100), 2) if not is_cancelled else 0
    net_amount = order_total - discount + delivery_fee
    
    orders_data.append({
        'order_id': i,
        'customer_id': customer_id,
        'restaurant_id': restaurant_id,
        'partner_id': random.randint(1, NUM_PARTNERS),
        'coupon_id': coupon_id,
        'order_time': order_time,
        'expected_delivery_time': expected_delivery,
        'actual_delivery_time': actual_delivery,
        'order_status': status,
        'total_amount': round(order_total, 2),
        'discount_amount': round(discount, 2),
        'delivery_fee': delivery_fee,
        'net_amount': round(net_amount, 2)
    })
    
    # Payment
    if status == 'Delivered' or (status == 'Cancelled' and random.random() < 0.2): # Some cancelled orders are refunded
        payments_data.append({
            'payment_id': i,
            'order_id': i,
            'payment_method': random.choice(['Credit Card', 'UPI', 'Debit Card', 'Wallet', 'Cash on Delivery']),
            'payment_status': 'Completed' if status == 'Delivered' else 'Refunded',
            'transaction_time': order_time + timedelta(minutes=random.randint(1, 5)),
            'amount': round(net_amount, 2)
        })
        
    # Reviews
    if status == 'Delivered' and random.random() < 0.4: # 40% of delivered orders get a review
        # If delayed, higher chance of low rating
        if is_delayed:
            rating = random.randint(1, 3)
        else:
            rating = random.randint(3, 5)
            
        reviews_data.append({
            'review_id': len(reviews_data) + 1,
            'order_id': i,
            'customer_id': customer_id,
            'restaurant_id': restaurant_id,
            'rating': rating,
            'comments': fake.sentence() if random.random() < 0.5 else None,
            'review_date': actual_delivery + timedelta(hours=random.randint(1, 48))
        })

df_orders = pd.DataFrame(orders_data)
df_orders.to_csv(f"{OUT_DIR}/orders.csv", index=False)

df_order_items = pd.DataFrame(order_items_data)
df_order_items.to_csv(f"{OUT_DIR}/order_items.csv", index=False)

df_payments = pd.DataFrame(payments_data)
df_payments.to_csv(f"{OUT_DIR}/payments.csv", index=False)

df_reviews = pd.DataFrame(reviews_data)
df_reviews.to_csv(f"{OUT_DIR}/reviews.csv", index=False)

print(f"✅ Generated {NUM_ORDERS} orders.")
print(f"✅ Generated {len(order_items_data)} order items.")
print(f"✅ Generated {len(payments_data)} payments.")
print(f"✅ Generated {len(reviews_data)} reviews.")
print("🎉 ALL SYNTHETIC DATA GENERATED SUCCESSFULLY!")
