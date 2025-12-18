import boto3
import pandas as pd
import os
from io import StringIO

def extract_from_minio():
    """Extract data from MinIO"""
    print("Starting extraction from MinIO...")
    
    # MinIO configuration
    endpoint = os.getenv('MINIO_ENDPOINT', 'minio:9000')
    access_key = os.getenv('MINIO_ACCESS_KEY', 'minioadmin')
    secret_key = os.getenv('MINIO_SECRET_KEY', 'minioadmin123')
    bucket_name = 'raw-data'
    file_key = 'sales_data.csv'
    
    # Connect to MinIO
    s3_client = boto3.client(
        's3',
        endpoint_url=f'http://{endpoint}',
        aws_access_key_id=access_key,
        aws_secret_access_key=secret_key,
        config=boto3.session.Config(signature_version='s3v4')
    )
    
    try:
        # Download file
        response = s3_client.get_object(Bucket=bucket_name, Key=file_key)
        content = response['Body'].read().decode('utf-8')
        
        # Load into DataFrame
        df = pd.read_csv(StringIO(content))
        
        print(f"✓ Extraction complete: {len(df)} records")
        print(f"✓ Columns: {list(df.columns)}")
        
        # Save temporarily
        df.to_csv('/opt/airflow/data/temp_extracted.csv', index=False)
        
        return True
        
    except Exception as e:
        print(f"✗ Extraction failed: {str(e)}")
        raise