import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sales_dataset(num_records=500000, output_file='data/sales_data.csv'):
    """
    Generate a realistic sales dataset (~200-300 MB)
    """
    print(f"Generating {num_records} records...")
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    # Categories and products
    categories = ['Electronics', 'Clothing', 'Food', 'Home', 'Sports', 'Books', 'Toys', 'Health']
    products = {
        'Electronics': ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Camera'],
        'Clothing': ['Shirt', 'Pants', 'Dress', 'Jacket', 'Shoes'],
        'Food': ['Snacks', 'Beverages', 'Frozen', 'Fresh', 'Bakery'],
        'Home': ['Furniture', 'Decor', 'Kitchen', 'Bedding', 'Storage'],
        'Sports': ['Equipment', 'Apparel', 'Accessories', 'Footwear', 'Outdoor'],
        'Books': ['Fiction', 'Non-fiction', 'Educational', 'Comics', 'Magazines'],
        'Toys': ['Action Figures', 'Dolls', 'Games', 'Puzzles', 'Educational'],
        'Health': ['Vitamins', 'Supplements', 'Personal Care', 'Medical', 'Fitness']
    }
    
    regions = ['North', 'South', 'East', 'West', 'Central']
    payment_methods = ['Credit Card', 'Debit Card', 'Cash', 'PayPal', 'Mobile Payment']
    
    # Generate date range (last 2 years)
    start_date = datetime.now() - timedelta(days=730)
    
    data = {
        'transaction_id': [f'TXN{str(i).zfill(8)}' for i in range(num_records)],
        'date': [start_date + timedelta(days=random.randint(0, 730)) for _ in range(num_records)],
        'category': np.random.choice(categories, num_records),
        'product': [],
        'quantity': np.random.randint(1, 20, num_records),
        'unit_price': np.random.uniform(5, 500, num_records).round(2),
        'total_amount': [],
        'customer_id': [f'CUST{random.randint(1000, 9999)}' for _ in range(num_records)],
        'region': np.random.choice(regions, num_records),
        'payment_method': np.random.choice(payment_methods, num_records),
        'discount_percentage': np.random.choice([0, 5, 10, 15, 20], num_records, p=[0.5, 0.2, 0.15, 0.1, 0.05]),
        'customer_rating': np.random.choice([1, 2, 3, 4, 5, None], num_records, p=[0.02, 0.05, 0.13, 0.35, 0.40, 0.05])
    }
    
    # Generate products based on categories
    for cat in data['category']:
        data['product'].append(random.choice(products[cat]))
    
    # Calculate total amount
    data['total_amount'] = [
        round(q * p * (1 - d/100), 2) 
        for q, p, d in zip(data['quantity'], data['unit_price'], data['discount_percentage'])
    ]
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Introduce some data quality issues for cleaning demonstration
    # 1. Missing values (5% random)
    for col in ['customer_rating', 'discount_percentage', 'payment_method']:
        missing_indices = np.random.choice(df.index, size=int(len(df) * 0.05), replace=False)
        df.loc[missing_indices, col] = np.nan
    
    # 2. Duplicates (1%)
    duplicate_indices = np.random.choice(df.index, size=int(len(df) * 0.01), replace=False)
    df = pd.concat([df, df.loc[duplicate_indices]], ignore_index=True)
    
    # 3. Outliers (add some extreme values)
    outlier_indices = np.random.choice(df.index, size=100, replace=False)
    df.loc[outlier_indices, 'unit_price'] = np.random.uniform(5000, 10000, 100)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    file_size_mb = df.memory_usage(deep=True).sum() / (1024 * 1024)
    
    print(f"Dataset generated successfully!")
    print(f"Total records: {len(df)}")
    print(f"Estimated size: {file_size_mb:.2f} MB")
    print(f"File saved to: {output_file}")
    
    return df

if __name__ == "__main__":
    generate_sales_dataset()