import pandas as pd
#Load the Dataset
def load_data():
    df=pd.read_csv("../data/Superstore_Dataset.csv", encoding='latin1')
    return df


import pandas as pd
import numpy as np
import os
from pandas.api.types import is_period_dtype, is_categorical_dtype

def save_clean_data(df: pd.DataFrame, path: str):
    """
    Save a cleaned DataFrame safely to Parquet.
    - Converts pandas-only dtypes (Period, Category) to portable types.
    - Ensures data can be read safely across environments.
    """
    df_to_save = df.copy()

    # Convert Period columns → string
    for col in df_to_save.columns:
        if is_period_dtype(df_to_save[col]):
            df_to_save[col] = df_to_save[col].astype(str)

    # Convert Categorical columns → string
    for col in df_to_save.columns:
        if is_categorical_dtype(df_to_save[col]):
            df_to_save[col] = df_to_save[col].astype(str)

    # Optional: ensure integer columns are stored as plain ints
    for col in df_to_save.select_dtypes(include='integer').columns:
        df_to_save[col] = df_to_save[col].astype(np.int64)

    # Save
    os.makedirs(os.path.dirname(path), exist_ok=True)
    df_to_save.to_parquet(path, index=False, engine='pyarrow')
    print(f"✅ Clean dataset saved successfully → {path}")


def load_clean_data(path: str) -> pd.DataFrame:
    df = pd.read_parquet(path, dtype_backend='numpy_nullable')

    for col in df.columns:
        if any(keyword in col.lower() for keyword in ['date']):
            try:
                #df[col] = pd.to_datetime(df[col], errors='ignore')
                df[col] = pd.to_datetime(df[col])
            except Exception:
                pass

    print(f"✅ Clean dataset loaded successfully → {path}")
    return df