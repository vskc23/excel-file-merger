import os
import pandas as pd

def merge_excels(input_folder, output_file):
    """
    Merges all Excel files in the given folder into a single Excel file.
    Column headers are kept only once from the first file.
    """
    # Get all .xlsx files and sort them
    all_files = [f for f in os.listdir(input_folder) if f.endswith(".xlsx")]
    all_files.sort()
    
    merged_df = pd.DataFrame()
    
    # Process each file
    for idx, file in enumerate(all_files):
        file_path = os.path.join(input_folder, file)
        df = pd.read_excel(file_path)
        
        if idx == 0:
            merged_df = df  # First file with headers
        else:
            merged_df = pd.concat([merged_df, df], ignore_index=True)  # Append data
    
    # Save merged file
    merged_df.to_excel(output_file, index=False)
    print(f"Successfully merged {len(all_files)} files into {output_file}")


if __name__ == "__main__":
    input_folder = "C:\\Users\\kckri\\Desktop\\Merge_Files\\input_files"
    output_file = "C:\\Users\\kckri\\Desktop\\Merge_Files\\output_files\\merged_file.xlsx"
    
    merge_excels(input_folder, output_file)
    
