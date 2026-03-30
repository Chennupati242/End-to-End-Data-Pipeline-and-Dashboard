import pandas as pd
import numpy as np
from sqlalchemy import create_engine

# We use 'localhost' because the database 
engine = create_engine('postgresql://localhost:5432/pipeline_db')

# Create the 200,000 records
print("Generating 200,000 records")
data = {
    'id': range(1, 200001),
    'product': np.random.choice(['Laptop', 'Tablet', 'Phone'], 200000),
    'price': np.random.uniform(100, 1000, 200000).round(2),
    'quantity': np.random.randint(1, 5, 200000),
    'timestamp': pd.date_range(start='2024-01-01', periods=200000, freq='min')
}
df = pd.DataFrame(data)

#Automation: Calculate Total Revenue
df['total_revenue'] = df['price'] * df['quantity']

# Push to TablePlus
print("Pushing data to TablePlus...")
df.to_sql('sales_data', engine, if_exists='replace', index=False)

print("Success!")