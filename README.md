# Problem Statement

Over time, LinkedIn posts saved using the platform’s built-in “Saved” feature accumulated without any meaningful classification or structure.
This made navigation difficult, retrieval inefficient, and prevented the information from integrating into my personal knowledge workspace for long-term use.

# Workflow

- A LinkedIn post URL is submitted through a Google Form along with basic metadata.

- Each submission is automatically recorded in a connected Google Sheet.

- A Python script, authenticated via a Google Cloud Console service account, reads the sheet data, processes unhandled entries, and creates or appends structured records into categorized Word documents (.docx) based on tags.

- Each processed entry is marked in the Google Sheet to ensure duplicate-safe execution.

# Current Limitations

1. URLs must be manually pasted into the Google Form.

2. The system currently supports single-tag classification per post.

3. Automatic content summarization is not available.

# Planned Improvements

1. Multi-tag support using Notion or a database-backed system

2. Automated post summarization using NLP models

3. Browser extension or bookmarklet for one-click post capture

# Tech Stack

1. Python

2. Google Sheets API (gspread, oauth2client)

3. Google Forms

4. python-docx

5. Google Cloud Console (Service Account authentication)


- Sensitive files such as service account credentials are excluded from version control.