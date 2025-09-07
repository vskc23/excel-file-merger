import os
import pandas as pd
import re
from datetime import datetime

def merge_excels_by_date(input_folder, output_folder, target_date=None):
    """
    Merges Excel files that match a specific date pattern.
    Expected filename format: data_YYYY-MM-DD_*.xlsx or *_YYYY-MM-DD.xlsx
    """
    if target_date is None:
        target_date = datetime.now().strftime("%Y-%m-%d")
    
    # Regex pattern to match files with date in filename
    date_pattern = rf".*{re.escape(target_date)}.*\.xlsx$"
    
    # Get all .xlsx files that match today's date
    all_files = [f for f in os.listdir(input_folder) if f.endswith(".xlsx")]
    matching_files = [f for f in all_files if re.search(date_pattern, f)]
    matching_files.sort()
    
    if not matching_files:
        print(f"No files found for date: {target_date}")
        return
    
    merged_df = pd.DataFrame()
    
    # Process each matching file
    for idx, file in enumerate(matching_files):
        file_path = os.path.join(input_folder, file)
        df = pd.read_excel(file_path)
        
        if idx == 0:
            merged_df = df  # First file with headers
        else:
            merged_df = pd.concat([merged_df, df], ignore_index=True)  # Append data
    
    # Create output filename with date
    output_file = os.path.join(output_folder, f"merged_{target_date}.xlsx")
    
    # Save merged file
    merged_df.to_excel(output_file, index=False)
    print(f"Successfully merged {len(matching_files)} files for {target_date} into {output_file}")
    return output_file


if __name__ == "__main__":
    input_folder = "C:\\Users\\kckri\\Desktop\\Merge_Files\\input_files"
    output_folder = "C:\\Users\\kckri\\Desktop\\Merge_Files\\output_files"
    
    # Merge files for today's date (or specify a date like "2025-01-15")
    merge_excels_by_date(input_folder, output_folder)
