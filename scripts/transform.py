import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder
import numpy as np

def transform_and_aggregate():
    """Transform and aggregate the data"""
    print("Starting transformation and aggregation...")
    
    # Load cleaned data
    df = pd.read_csv('/opt/airflow/data/temp_cleaned.csv')
    df['date'] = pd.to_datetime(df['date'])
    
    # 1. Feature Engineering
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day_of_week'] = df['date'].dt.dayofweek
    df['revenue'] = df['total_amount']
    
    print("✓ Created time-based features")
    
    # 2. Normalize numerical columns
    scaler = StandardScaler()
    numerical_cols = ['quantity', 'unit_price', 'total_amount']
    
    df[numerical_cols] = scaler.fit_transform(df[numerical_cols])
    print("✓ Normalized numerical features")
    
    # 3. Encode categorical variables
    le = LabelEncoder()
    categorical_cols = ['category', 'region', 'payment_method']
    
    for col in categorical_cols:
        df[f'{col}_encoded'] = le.fit_transform(df[col])
    
    print("✓ Encoded categorical features")
    
    # 4. Heavy Aggregations
    aggregations = df.groupby(['category', 'region', 'year', 'month']).agg({
        'transaction_id': 'count',
        'revenue': ['sum', 'mean', 'median'],
        'quantity': ['sum', 'mean'],
        'customer_rating': 'mean',
        'discount_percentage': 'mean'
    }).reset_index()
    
    # Flatten column names
    aggregations.columns = ['_'.join(col).strip('_') for col in aggregations.columns.values]
    
    print(f"✓ Created aggregations: {len(aggregations)} summary records")
    
    # 5. Create final processed dataset
    # Keep original with new features
    df_processed = df.copy()
    
    print(f"Final transformed records: {len(df_processed)}")
    
    # Save both datasets
    df_processed.to_csv('/opt/airflow/data/temp_transformed.csv', index=False)
    aggregations.to_csv('/opt/airflow/data/temp_aggregated.csv', index=False)
    
    return True