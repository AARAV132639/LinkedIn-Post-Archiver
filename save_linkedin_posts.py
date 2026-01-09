import gspread #python library to read/write google sheets
from oauth2client.service_account import ServiceAccountCredentials #Used for authenticating via a Google Service Account Using a JSON Key file
from docx import Document #to create and edit .docx word file
from datetime import datetime #to stamp the current date inside each document
from pathlib import Path #Os safe way to handle file paths
import time # To slow down sheet updates slighlty to avoid Google API rate limits

# -------- CONFIG --------
BASE_FOLDER = Path(
    r"C:\Users\Lenovo\Desktop\Linked In docs\LinkedIn_automation\LinkedIn_Saves"
)
""" 
o Root folder where all word docs will be stored
o Each document is named using the tag
o Path() ensures Windows/Linux compatibility
"""
SHEET_NAME = "LinkedIn_Saves_Raw" #Name of the google sheet. Script assumes first workshet

# -------- GOOGLE AUTH --------
"""
1. This is the critical part
2. Defines permission for the service account
3. The serivice account can read/write sheet+drive access
"""
scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

SCRIPT_DIR = Path(__file__).resolve().parent #gets the directory where this python file lives. Makes script portable
CREDS_PATH = SCRIPT_DIR / "credentials.json" #full path to google service account credentials. (git ignored)

#Loads credentials from json. Attaches permissions (scope) to them
creds = ServiceAccountCredentials.from_json_keyfile_name(
    CREDS_PATH, scope
)

client = gspread.authorize(creds) #creates an authenticated google sheets client

print(" Authorized") #for visual confirmation

sheet = client.open(SHEET_NAME).sheet1 #Opens the spreadsheet. Selects first worksheet
rows = sheet.get_all_values() #Fethces entire sheet as a list of rows. Each row= list of strings

headers_raw = rows[0] #first row--> column headers
headers = [h.strip().lower() for h in headers_raw] #normalized headers. Makes column lookup case-insensitive and whitespace safe
data_rows = rows[1:] #all rows except header. These are data rows

print("Headers mapped:", headers) #Debug visibility to check whether all headers are being included or not

# -------- COLUMN INDEXES --------
#Dynamic mapping of columns by name. Order Of columns no longer matter
url_idx = headers.index("linked in post url")
desc_idx = headers.index("short description (why this post matters")
tag_idx = headers.index("tag")
processed_idx = headers.index("processed")

BASE_FOLDER.mkdir(parents=True, exist_ok=True) #Creates a folder if missing
#exist_ok=true---> No crash if it already exists

# -------- PROCESS ROWS(this is the main processing loop) --------
for i, row in enumerate(data_rows, start=2):  # start=2 → actual sheet row number
    processed_value = row[processed_idx].strip().lower()

    if processed_value == "yes":
        continue

    print(f"Processing row {i}") #debug output

    try:
        url = row[url_idx].strip()
        description = row[desc_idx].strip()
        tag = row[tag_idx].strip()

        if not url or not tag:
            continue

        doc_path = BASE_FOLDER / f"{tag}.docx"
        doc = Document(doc_path) if doc_path.exists() else Document()

        #Adding meta deta section
        doc.add_paragraph("-" * 32)
        doc.add_paragraph(f"Date: {datetime.now().date()}")
        doc.add_paragraph("Source: LinkedIn")
        doc.add_paragraph(f"Tag: {tag}\n")
        doc.add_paragraph("Description:")
        doc.add_paragraph(description + "\n")
        doc.add_paragraph("URL:")
        doc.add_paragraph(url)

        doc.save(doc_path) #writes to disk

        # Mark as processed. google sheet updated
        sheet.update_cell(i, processed_idx + 1, "YES")

        print(f"✔ Row {i} saved and marked")
        time.sleep(0.3) #Prevents api throttling

    except Exception as e:
        print(f"⚠ Error in row {i}: {e}") #one row failing does not kill the script

print(" Duplicate-safe run complete") #clean execution done