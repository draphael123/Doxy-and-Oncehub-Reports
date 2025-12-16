"""
Script to upload Excel file to Google Sheets using gspread library.

Prerequisites:
1. Install required packages:
   pip install gspread pandas openpyxl gspread-dataframe

2. Set up Google Sheets API:
   - Go to https://console.cloud.google.com/
   - Create a new project or select existing one
   - Enable Google Sheets API
   - Create credentials (Service Account)
   - Download the JSON key file
   - Share your Google Sheet with the service account email (found in the JSON file)

3. Update the variables below:
   - SERVICE_ACCOUNT_FILE: path to your downloaded JSON key file
   - SPREADSHEET_NAME: name for your new Google Sheet (or SPREADSHEET_ID if using existing)
"""

import gspread
from gspread_dataframe import set_with_dataframe
import pandas as pd
from google.oauth2.service_account import Credentials

# Configuration
SERVICE_ACCOUNT_FILE = 'Service account key.json'  # Path to your service account JSON key
SPREADSHEET_ID = '19o0K2gWw8VS6o5uf4mI8C_21FuS1bCnAUJn2YS2ocJU'  # Set this to your spreadsheet ID (from the URL) if using existing spreadsheet
SPREADSHEET_NAME = 'Doxy and Oncehub Reports Weekly'  # Name for new spreadsheet (if creating new)
EXCEL_FILE = 'Oncehub_Doxy Report - 12-6 update (1).xlsx'

def upload_excel_to_google_sheets():
    # Authenticate
    scope = ['https://spreadsheets.google.com/feeds',
             'https://www.googleapis.com/auth/drive']
    
    creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=scope)
    client = gspread.authorize(creds)
    
    # Open existing spreadsheet or create new one
    if SPREADSHEET_ID:
        try:
            spreadsheet = client.open_by_key(SPREADSHEET_ID)
            print(f"Opened existing spreadsheet: {spreadsheet.title}")
        except Exception as e:
            print(f"Error opening spreadsheet: {e}")
            print("Make sure you've shared the spreadsheet with: oncehubdoxy@arctic-study-222115.iam.gserviceaccount.com")
            return
    else:
        try:
            spreadsheet = client.create(SPREADSHEET_NAME)
            print(f"Created new spreadsheet: {SPREADSHEET_NAME}")
        except Exception as e:
            print(f"Error creating spreadsheet: {e}")
            print("\nTo use an existing spreadsheet:")
            print("1. Create a Google Sheet manually")
            print("2. Share it with: oncehubdoxy@arctic-study-222115.iam.gserviceaccount.com")
            print("3. Copy the Spreadsheet ID from the URL and set SPREADSHEET_ID in the script")
            return
    
    # Read Excel file
    try:
        excel_file = pd.ExcelFile(EXCEL_FILE)
    except PermissionError:
        print(f"\n❌ Error: Cannot read '{EXCEL_FILE}'")
        print("Please close the Excel file if it's open in Microsoft Excel or another program.")
        print("Then run this script again.")
        return
    except Exception as e:
        print(f"\n❌ Error reading Excel file: {e}")
        return
    
    # Upload each sheet
    for sheet_name in excel_file.sheet_names:
        print(f"Uploading sheet: {sheet_name}")
        
        # Read the sheet
        df = pd.read_excel(excel_file, sheet_name=sheet_name)
        
        # Create worksheet in Google Sheets
        try:
            worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1000, cols=26)
        except:
            # If sheet already exists, get it
            worksheet = spreadsheet.worksheet(sheet_name)
            worksheet.clear()
        
        # Upload data
        if not df.empty:
            set_with_dataframe(worksheet, df)
        else:
            # If empty, just set headers
            if len(df.columns) > 0:
                # Set headers in the first row
                header_row = df.columns.tolist()
                worksheet.append_row(header_row)
                print(f"    (Sheet is empty, only headers uploaded)")
        
        print(f"  [OK] Uploaded {sheet_name}")
    
    # Remove default "Sheet1" if it exists
    try:
        default_sheet = spreadsheet.worksheet('Sheet1')
        spreadsheet.del_worksheet(default_sheet)
    except:
        pass
    
    print(f"\n[SUCCESS] Upload complete!")
    print(f"Spreadsheet URL: {spreadsheet.url}")
    print(f"Spreadsheet ID: {spreadsheet.id}")

if __name__ == '__main__':
    upload_excel_to_google_sheets()

