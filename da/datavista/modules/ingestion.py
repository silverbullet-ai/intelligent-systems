import pandas as pd


def load_csv(file):
    """
    Load a CSV file into a Pandas DataFrame.

    Parameters:
        file: CSV file path or file-like object.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    return pd.read_csv(file)