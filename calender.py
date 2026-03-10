from __future__ import print_function
import datetime
import os.path

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Read-only permission
SCOPES = ['https://www.googleapis.com/auth/calendar.readonly']

def authenticate_google():
    creds = None

    # Load saved token if exists
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If no token, login
    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)

        # Save token for next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return creds


def get_events_for_date(date_str):

    creds = authenticate_google()

    service = build('calendar', 'v3', credentials=creds)

    # Convert date to datetime range
    start_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    end_date = start_date + datetime.timedelta(days=1)

    time_min = start_date.isoformat() + 'Z'
    time_max = end_date.isoformat() + 'Z'

    events_result = service.events().list(
        calendarId='primary',
        timeMin=time_min,
        timeMax=time_max,
        singleEvents=True,
        orderBy='startTime'
    ).execute()

    events = events_result.get('items', [])

    if not events:
        print("No events found on", date_str)
        return

    print(f"\nEvents on {date_str}:\n")

    for event in events:

        start = event['start'].get('dateTime', event['start'].get('date'))
        end = event['end'].get('dateTime', event['end'].get('date'))
        summary = event.get('summary', 'No Title')

        print("Title :", summary)
        print("Start :", start)
        print("End   :", end)
        print("------------------------")


if __name__ == "__main__":

    # Enter the date you want
    date_to_fetch = input("Enter the date (YYYY-MM-DD): ")

    get_events_for_date(date_to_fetch)