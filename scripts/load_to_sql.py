import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    'mssql+pyodbc://localhost\\SQLEXPRESS/master'
    '?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes'
)

df = pd.read_csv('data/processed/retail_cleaned.csv')
df.to_sql('retail_clean', engine, if_exists='replace', index=False)
print(f"Loaded {len(df)} rows into retail_clean")