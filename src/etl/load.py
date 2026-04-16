from src.warehouse.db import save_to_sqlite

def load_data(df):
    """
    Load cleaned data into SQLite.
    """
    save_to_sqlite(df, table_name="cleaned_data")