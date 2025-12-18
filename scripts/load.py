import pandas as pd
from sqlalchemy import create_engine
import os

def load_to_postgres():
    """Load processed data to PostgreSQL"""
    print("Starting load to PostgreSQL...")
    
    # PostgreSQL configuration
    host = os.getenv('POSTGRES_HOST', 'postgres')
    port = os.getenv('POSTGRES_PORT', '5432')
    user = os.getenv('POSTGRES_USER', 'airflow')
    password = os.getenv('POSTGRES_PASSWORD', 'airflow123')
    database = os.getenv('POSTGRES_DB', 'pipeline_db')
    
    # Create connection
    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{database}')
    
    try:
        # Load transformed data
        df_processed = pd.read_csv('/opt/airflow/data/temp_transformed.csv')
        df_aggregated = pd.read_csv('/opt/airflow/data/temp_aggregated.csv')
        
        # Load to PostgreSQL
        df_processed.to_sql('processed_sales', engine, if_exists='replace', index=False, chunksize=1000)
        print(f"✓ Loaded {len(df_processed)} records to 'processed_sales' table")
        
        df_aggregated.to_sql('sales_aggregations', engine, if_exists='replace', index=False, chunksize=1000)
        print(f"✓ Loaded {len(df_aggregated)} records to 'sales_aggregations' table")
        
        print("✓ Load complete!")
        
        return True
        
    except Exception as e:
        print(f"✗ Load failed: {str(e)}")
        raise
    finally:
        engine.dispose()