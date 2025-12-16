# How to Upload Excel File to Google Sheets

## Option 1: Manual Upload (Easiest - Recommended)

1. **Open Google Sheets**
   - Go to https://sheets.google.com
   - Sign in to your Google account

2. **Create a new spreadsheet**
   - Click the "+" button or "Blank" to create a new spreadsheet

3. **Import your Excel file**
   - Click **File** → **Import**
   - Click the **Upload** tab
   - Drag and drop your Excel file (`Oncehub_Doxy Report - 12-6 update (1).xlsx`) or click "Select a file from your device"
   - Choose import settings:
     - **Import location**: "Create new spreadsheet" (recommended) or "Insert new sheet(s)"
     - **Import data**: "Replace spreadsheet" or "Insert new sheet(s)"
   - Click **Import data**

4. **Done!** Your Excel file with all sheets will be uploaded to Google Sheets.

---

## Option 2: Automated Upload (Using Python)

If you want to automate this process, you can use the provided Python script.

### Step 1: Install Required Packages
```bash
pip install gspread pandas openpyxl gspread-dataframe google-auth
```

### Step 2: Set Up Google Sheets API

1. **Go to Google Cloud Console**
   - Visit https://console.cloud.google.com/
   - Sign in with your Google account

2. **Create a Project**
   - Click "Select a project" → "New Project"
   - Give it a name (e.g., "Sheets Upload")
   - Click "Create"

3. **Enable Google Sheets API**
   - In the search bar, type "Google Sheets API"
   - Click on it and press "Enable"

4. **Create Credentials**
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "Service Account"
   - Give it a name (e.g., "sheets-uploader")
   - Click "Create and Continue"
   - Skip optional steps and click "Done"

5. **Create Key**
   - Click on the service account you just created
   - Go to "Keys" tab
   - Click "Add Key" → "Create new key"
   - Choose "JSON" format
   - Download the JSON file
   - **Save it in your project folder** (e.g., `service-account-key.json`)

6. **Share Your Google Sheet** (if using existing sheet)
   - Open the JSON file and find the `client_email` field
   - Copy that email address
   - Create a new Google Sheet (or use existing one)
   - Click "Share" button
   - Paste the service account email and give it "Editor" access

### Step 3: Update and Run the Script

1. **Edit `upload_to_google_sheets.py`**
   - Update `SERVICE_ACCOUNT_FILE` with the path to your downloaded JSON file
   - Update `SPREADSHEET_NAME` if you want a different name

2. **Run the script**
   ```bash
   python upload_to_google_sheets.py
   ```

3. **Get the URL**
   - The script will print the spreadsheet URL
   - Open it in your browser to view your uploaded data

---

## Quick Comparison

| Method | Pros | Cons |
|--------|------|------|
| **Manual Upload** | • No setup required<br>• Works immediately<br>• No coding needed | • One-time manual process |
| **Automated Script** | • Can be automated<br>• Good for regular updates | • Requires API setup<br>• More technical |

**Recommendation**: Use **Option 1 (Manual Upload)** unless you need to automate this process regularly.



