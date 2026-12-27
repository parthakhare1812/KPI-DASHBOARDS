from pathlib import Path
import numpy as np
import pandas as pd

SEED = 20261227
N_ORDERS = 12000
rng = np.random.default_rng(SEED)
root = Path(__file__).resolve().parents[1]

dates = pd.to_datetime(rng.integers(
    pd.Timestamp('2024-01-01').value // 10**9,
    pd.Timestamp('2025-12-31').value // 10**9,
    N_ORDERS
), unit='s').normalize()
regions = ['North', 'South', 'East', 'West', 'Central']
region = rng.choice(regions, N_ORDERS, p=[.23, .22, .17, .21, .17])
places = {
 'North': [('Delhi','Delhi'),('Jaipur','Rajasthan'),('Chandigarh','Chandigarh'),('Lucknow','Uttar Pradesh')],
 'South': [('Bengaluru','Karnataka'),('Chennai','Tamil Nadu'),('Hyderabad','Telangana'),('Kochi','Kerala')],
 'East': [('Kolkata','West Bengal'),('Bhubaneswar','Odisha'),('Guwahati','Assam'),('Patna','Bihar')],
 'West': [('Mumbai','Maharashtra'),('Pune','Maharashtra'),('Ahmedabad','Gujarat'),('Surat','Gujarat')],
 'Central': [('Bhopal','Madhya Pradesh'),('Indore','Madhya Pradesh'),('Nagpur','Maharashtra'),('Raipur','Chhattisgarh')]
}
cities, states = [], []
for r in region:
    city, state = places[r][rng.integers(0, len(places[r]))]
    cities.append(city); states.append(state)
products = {
 'Technology': [('Laptop',52000,39000),('Smartphone',24000,18000),('Monitor',14500,10300),('Headphones',3200,1900)],
 'Furniture': [('Office Chair',8500,5600),('Desk',12500,8500),('Bookshelf',7200,4700)],
 'Office Supplies': [('Printer Paper',450,270),('Ink Cartridge',1800,1120),('Notebook',120,55),('Pen Set',250,110)],
 'Home & Kitchen': [('Mixer Grinder',4200,2700),('Cookware Set',3600,2250),('Storage Box',650,330)],
 'Apparel': [('Formal Shirt',1600,820),('Jeans',2200,1250),('Jacket',3400,2100)]
}
categories = list(products)
category = rng.choice(categories, N_ORDERS, p=[.22,.16,.24,.18,.20])
product_names, prices, costs = [], [], []
for cat in category:
    name, price, cost = products[cat][rng.integers(0, len(products[cat]))]
    product_names.append(name); prices.append(price); costs.append(cost)
month = pd.Series(dates).dt.month.to_numpy()
season_factor = np.where(np.isin(month,[10,11,12]),1.18,1.0)
quantity = rng.choice([1,2,3,4,5], N_ORDERS, p=[.48,.27,.14,.07,.04])
unit_price = np.round(np.array(prices)*rng.normal(1,.035,N_ORDERS),2)
unit_cost = np.round(np.array(costs)*rng.normal(1,.025,N_ORDERS),2)
discount_pct = np.round(np.clip(rng.beta(1.8,9,N_ORDERS)*.45,0,.35),3)
gross = np.round(quantity*unit_price*season_factor,2)
discount = np.round(gross*discount_pct,2)
revenue = np.round(gross-discount,2)
total_cost = np.round(quantity*unit_cost,2)
profit = np.round(revenue-total_cost,2)

df = pd.DataFrame({
 'order_id':[f'ORD-{i:06d}' for i in range(1,N_ORDERS+1)],
 'order_date':pd.Series(dates).dt.strftime('%Y-%m-%d'), 'region':region,
 'state':states, 'city':cities,
 'sales_channel':rng.choice(['Online','Retail Store','Distributor'],N_ORDERS,p=[.48,.37,.15]),
 'customer_segment':rng.choice(['Consumer','Corporate','Small Business'],N_ORDERS,p=[.56,.27,.17]),
 'product_category':category, 'product_name':product_names, 'quantity':quantity,
 'unit_price_inr':unit_price, 'discount_pct':discount_pct,
 'gross_sales_inr':gross, 'discount_amount_inr':discount,
 'net_revenue_inr':revenue, 'unit_cost_inr':unit_cost,
 'total_cost_inr':total_cost, 'profit_inr':profit
})
out = root/'data'/'synthetic_sales_orders.csv'
out.parent.mkdir(parents=True,exist_ok=True)
df.to_csv(out,index=False)
print(f'Wrote {len(df):,} synthetic rows to {out}')
