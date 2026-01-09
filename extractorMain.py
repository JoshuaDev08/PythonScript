import os
import pandas as pd
from db.db_connection import get_connection
from network.network_connection import check_bridge_connection
from staging.staging_handler import update_staging
from logs.logging import log_info, log_error
from csv_reader import read_csv_files
from dotenv import load_dotenv

load_dotenv()

bridge_share = os.getenv("BRIDGE_SHARE")
bridge_host = os.getenv("BRIDGE_HOST")

def check_connection():

    connected, message = check_bridge_connection(bridge_host, bridge_share)

    if not connected:
        print("❌", message)
        return

    print("✅", message)
    print("📂 Safe to read CSV files")
    

def main():
    try:
        conn = get_connection()
        print("Database connection established successfully.")
        # log_info("Database connection established successfully.")
      
        csv_files = read_csv_files(bridge_share)
        
        for filename, df in csv_files.items():
            print(f"\nFile: {filename}")
            first5rows = df.tail(5)
            print(first5rows)
            
            new_rows = update_staging(first5rows)
            if not new_rows.empty:
                print(f"{len(new_rows)} new rows will be inserted into DB")
            else:
                print("No new rows found in staging")
        
    except Exception as e:
        print("❌ Database connection failed")
        # log_error("❌ Database connection failed")
        print(e)
    
if __name__ == "__main__":
    main()