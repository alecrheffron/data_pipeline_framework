def clean_data(df):
    """
    Basic cleaning step.
    Replace or expand based on the project.
    """
    df = df.copy()
    df["value"] = df["value"].fillna(0)
    return df