import pandas as pd

df = pd.read_excel('data/raw/online_retail.xlsx') #how to read a xlsx
#df = pd.read_csv() for csv files

#print('Shape:', df.shape)
#print('\nColumns:', df.columns.tolist())
#print('\nDataTypes:\n', df.dtypes)
#print('\nFirst 5 rows:\n', df.head())
#print('\nMissing values:', df.isnull().sum())

def clean_retail_data(df):
    #make a copy of the data frame and keep amount of rows for checking
    df = df.copy()
    original_count = len(df)

    #dropping duplicate rows
    df = df.drop_duplicates()

    #using query() method to remove invioceNo with 'C' for cancelled
    df['InvoiceNo'] = df['InvoiceNo'].astype(str)
    df = df.query("InvoiceNo.str.startswith('C') == False")

    #drop rows with missing CustomerID (can't attribute sale)
    df = df.dropna(subset=['CustomerID'])

    #drop rows with missing Description
    df = df.dropna(subset=['Description'])
    #remove none-positive quantities/pricing using .query() method
    df = df.query("Quantity > 0 and UnitPrice > 0")
    #Clean Whitespac/casing in description
    df['Description'] = df['Description'].str.strip().str.upper()
    #fix types of CustomerId and Invoice Date (for case of it being string in csv)
    df['CustomerID'] = df['CustomerID'].astype(int)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

    #add a computed column called 'TotalPrice' for later analysis
    df['TotalPrice'] = df['Quantity'] *df['UnitPrice']

    #print out results
    print(f"CLeaned: {original_count} -> {len(df)} rows ({original_count - len(df)} removed)")
    return df

if __name__ == '__main__':
    raw = pd.read_excel('data/raw/online_retail.xlsx')
    cleaned = clean_retail_data(raw)
    cleaned.to_csv('data/processed/retail_cleaned.csv', index=False)
    print("Saved to data/processed/retail_cleaned.csv")