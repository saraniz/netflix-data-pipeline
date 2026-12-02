import pandas as pd


def extract_data(file_path):
    """Read a raw CSV file into a pandas DataFrame.

    Args:
        file_path (str): Path to the raw CSV file.

    Returns:
        pd.DataFrame: The extracted DataFrame.
    """
    df = pd.read_csv(file_path)
    return df
