

import pandas as pd
import os

def load_store_summary():
    file_path = os.path.join(os.path.dirname(__file__), "../data/store_summary_with_month_reasons.csv")
    print(file_path)
    df = pd.read_csv(file_path)
    print(df.head(1))
    return df

# df = load_store_summary()
# df.head()