import pandas as pd
from src.etl.transform import clean_data

def test_clean_data_fills_nulls():
    df = pd.DataFrame({"value": [1, None, 3]})
    cleaned = clean_data(df)
    assert cleaned["value"].isnull().sum() == 0