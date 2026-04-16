from sqlalchemy import create_engine

def save_to_sqlite(df, table_name="cleaned_data", db_name="pipeline.db"):
    """
    Save a dataframe to a SQLite database.
    """
    engine = create_engine(f"sqlite:///{db_name}")
    df.to_sql(table_name, engine, if_exists="replace", index=False)