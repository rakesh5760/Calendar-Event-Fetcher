# Google Calendar Events Fetcher (Python 3.14)

This project fetches events for a specific date from Google Calendar using the Google Calendar API.

The events can be created or managed from the Google Calendar mobile or web application.

## Features

- Authenticate with Google OAuth
- Fetch events for a specific date
- Reads events from the primary calendar
- Displays event title, start time, and end time

---

## Project Structure

project-folder/

│
├── google_calendar_events_by_date.py
├── credentials.json
├── token.json (auto-generated)
├── requirements.txt
└── README.md

---

## Prerequisites

- Python 3.11+
- Google account
- Access to Google Cloud Console

---

## Step 1: Create Google Cloud Project

1. Go to Google Cloud Console
2. Create a new project
3. Enable **Google Calendar API**

---

## Step 2: Create OAuth Credentials

1. Go to APIs & Services → Credentials
2. Click **Create Credentials**
3. Select **OAuth Client ID**
4. Choose **Desktop Application**
5. Download the file

Rename the downloaded file to:

credentials.json

Place it inside the project folder.

---

## Step 3: Install Dependencies

Install required Python libraries:

pip install -r requirements.txt

---

## Step 4: Run the Script

Run the script:

python google_calendar_events_by_date.py

When running for the first time:

- A browser window will open
- Login to your Google account
- Allow calendar access

A file called `token.json` will be created automatically.

---

## Step 5: Fetch Events for Specific Date

Inside the script modify:

date_to_fetch = "2026-03-10"

Format:

YYYY-MM-DD

Example:

2026-04-15

---

## Example Output

Events on 2026-03-10:

Title : Team Meeting  
Start : 2026-03-10T10:00:00+05:30  
End   : 2026-03-10T11:00:00+05:30

Title : Client Call  
Start : 2026-03-10T14:00:00+05:30  
End   : 2026-03-10T15:00:00+05:30

---

## Notes

- The script reads events from the **primary calendar**.
- Any events created in the Google Calendar mobile app will be accessible via the API.
- Authentication happens only once unless `token.json` is deleted.

---

## Security Warning

Do not commit the following files to GitHub:

- credentials.json
- token.json

Add them to `.gitignore`.

---

## Future Improvements

- Convert script into REST API
- Store events in a database
- Real-time event sync using webhooks
- Build a web dashboard
