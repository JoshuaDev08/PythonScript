import os
import pandas as pd
from logs.logging import log_info, log_error

STAGING_FILE = "staging/staging.txt"

def load_staging():
    """
    Loads staging TXT as DataFrame if it exists.
    Returns empty DataFrame if not exists.
    """
    if os.path.exists(STAGING_FILE):
        try:
            df = pd.read_csv(STAGING_FILE)
            log_info(f"Loaded staging file with {len(df)} records")
            return df
        except Exception as e:
            log_error(f"Failed to read staging file: {e}")
            return pd.DataFrame()
    else:
        log_info("Staging file does not exist yet")
        return pd.DataFrame()


def update_staging(new_data):
    """
    Compares new_data (DataFrame) with staging file.
    Appends only new rows to staging TXT file.
    
    Returns DataFrame of rows newly inserted into staging.
    """
    staging_df = load_staging()

    if staging_df.empty:
        # First time, insert all
        to_insert = new_data
    else:
        # Compare rows using all columns
        # Keep only rows that do NOT exist in staging
        to_insert = pd.merge(
            new_data, staging_df, 
            how='outer', indicator=True
        ).query('_merge=="left_only"').drop(columns=['_merge'])

    if to_insert.empty:
        log_info("No new records to insert into staging")
        return pd.DataFrame()
    
    # Append new rows to TXT file
    try:
        os.makedirs(os.path.dirname(STAGING_FILE), exist_ok=True)
        if os.path.exists(STAGING_FILE):
            to_insert.to_csv(STAGING_FILE, mode='a', index=False, header=False)
        else:
            to_insert.to_csv(STAGING_FILE, index=False, header=True)
        log_info(f"{len(to_insert)} new records added to staging")
    except Exception as e:
        log_error(f"Failed to update staging file: {e}")
        return pd.DataFrame()

    return to_insert
