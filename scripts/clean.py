import pandas as pd
import numpy as np

def clean_and_preprocess():
    """Clean and preprocess the data"""
    print("Starting data cleaning...")
    
    # Load extracted data
    df = pd.read_csv('/opt/airflow/data/temp_extracted.csv')
    initial_rows = len(df)
    
    print(f"Initial records: {initial_rows}")
    
    # 1. Remove duplicates
    df = df.drop_duplicates()
    print(f"✓ Removed {initial_rows - len(df)} duplicates")
    
    # 2. Handle missing values
    # Drop columns with >50% missing
    threshold = 0.5
    df = df.loc[:, df.isnull().mean() < threshold]
    
    # Fill numerical missing values with median
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    for col in numerical_cols:
        if df[col].isnull().any():
            df[col].fillna(df[col].median(), inplace=True)
    
    # Fill categorical missing values with mode
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df[col].isnull().any():
            df[col].fillna(df[col].mode()[0], inplace=True)
    
    print(f"✓ Handled missing values")
    
    # 3. Detect and remove outliers using IQR method
    for col in ['unit_price', 'total_amount']:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers_before = len(df)
        df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        outliers_removed = outliers_before - len(df)
        
        if outliers_removed > 0:
            print(f"✓ Removed {outliers_removed} outliers from {col}")
    
    # 4. Data type conversions
    df['date'] = pd.to_datetime(df['date'])
    
    print(f"Final cleaned records: {len(df)}")
    
    # Save cleaned data
    df.to_csv('/opt/airflow/data/temp_cleaned.csv', index=False)
    
    return True