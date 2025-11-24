import pandas as pd

def load_csv(csv_name):
    return pd.read_csv(f"../datasets/{csv_name}.csv")