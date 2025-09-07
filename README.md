# Excel File Merger

A Python script to merge multiple Excel files into a single file with both manual and automated options.

## Requirements

To run this script locally, you need to install:

- **Python 3.x** - Download from [python.org](https://www.python.org/downloads/)
- **pandas** - For Excel file handling and data manipulation
- **openpyxl** - Excel file engine (required by pandas for .xlsx files)

## Installation

1. Install Python 3 if you haven't already
2. Install the required packages using pip:

```bash
pip install pandas openpyxl
```

## Usage Options

### Option 1: Manual Merge (All Files)
1. Place your Excel files (.xlsx) in the `input_files` folder
2. Run the script:

```bash
python mergeFiles.py
```

3. The merged file will be saved as `merged_file.xlsx` in the `output_files` folder

### Option 2: Daily Automated Merge
For daily automation with date-based file filtering:

#### File Naming Convention
Name your Excel files with dates in `YYYY-MM-DD` format:
- `data_2025-01-15_001.xlsx`
- `sales_2025-01-15_morning.xlsx`
- `report_2025-01-15_final.xlsx`

#### Manual Daily Run
```bash
python mergeDailyFiles.py
```
This merges only files matching today's date and creates `merged_YYYY-MM-DD.xlsx`

#### Automated Daily Scheduling (Windows)

**Step 1: Setup Task Scheduler**
1. Press `Win + R`, type `taskschd.msc`, press Enter
2. Click "Create Basic Task..."
3. Name: `Excel Daily Merge`
4. Trigger: Daily at 4:00 PM
5. Action: Start a program
   - Program: `C:\Users\kckri\Desktop\Merge_Files\run_merge.bat`
   - Start in: `C:\Users\kckri\Desktop\Merge_Files`
6. Check "Open the Properties dialog" before clicking Finish
7. In Properties → General tab: Select "Run only when user is logged on"
8. Click OK

**Step 2: Test the Setup**
1. Right-click your task → "Run"
2. Check `output_files` folder for `merged_YYYY-MM-DD.xlsx`
3. Check `merge_log.txt` for execution logs

## What Each Script Does

- **`mergeFiles.py`** - Merges ALL Excel files in the input folder
- **`mergeDailyFiles.py`** - Merges only files matching today's date
- **`run_merge.bat`** - Batch script for Windows Task Scheduler automation

## Output

- Manual merge: `merged_file.xlsx`
- Daily merge: `merged_YYYY-MM-DD.xlsx` (e.g., `merged_2025-01-15.xlsx`)
- Execution logs: `merge_log.txt`
