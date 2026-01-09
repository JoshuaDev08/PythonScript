import os
import pandas as pd
from logs.logging import log_info, log_error

def read_csv_files(folder_path, extension=".csv"):
    """
    Reads all CSV files in the specified folder and returns a dictionary of DataFrames.

    Parameters:
        folder_path (str): Path to the folder containing CSV files
        extension (str): File extension to filter (default is ".csv")
    
    Returns:
        dict: {filename: DataFrame} for all CSVs read
    """
    csv_data = {}

    if not os.path.exists(folder_path):
        log_error(f"Folder does not exist: {folder_path}")
        return csv_data

    # List all CSV files
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(extension)]

    if not files:
        log_info(f"No CSV files found in {folder_path}")
        return csv_data

    for file in files:
        file_path = os.path.join(folder_path, file)
        try:
            df = pd.read_csv(file_path)
            csv_data[file] = df
            log_info(f"Successfully read CSV: {file}")
        except Exception as e:
            log_error(f"Failed to read CSV {file} | Error: {e}")

    return csv_data