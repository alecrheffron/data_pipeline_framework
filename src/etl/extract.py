import pandas as pd

def extract_data():
    """
    Placeholder extract step.
    Replace this with CSV load, API pull, or web scrape logic.
    """
    sample_data = {
        "name": ["A", "B", "C"],
        "value": [10, 20, None]
    }
    return pd.DataFrame(sample_data)