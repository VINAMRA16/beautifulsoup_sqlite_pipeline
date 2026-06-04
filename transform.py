import pandas as pd 

def clean_data(raw_data):
    if not raw_data:
        return None
    

    print("Transforming Data")
    df = pd.DataFrame(raw_data)

    df["price"] = df["price"].str.replace(r'[^\d.]', '', regex=True)

    df["price"] = pd.to_numeric(df["price"],errors='coerce').fillna(0)

    return df 