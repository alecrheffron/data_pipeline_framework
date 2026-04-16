from src.etl.extract import extract_data
from src.etl.transform import clean_data
from src.etl.load import load_data

def run_pipeline():
    df = extract_data()
    df_clean = clean_data(df)
    load_data(df_clean)
    print("Pipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()