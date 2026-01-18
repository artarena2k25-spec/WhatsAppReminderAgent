from googleapiclient.discovery import build
from google.oauth2 import service_account

SCOPES = ['https://www.googleapis.com/auth/calendar']
SERVICE_FILE = 'credentials.json'

def add_event(title, date_time):
    creds = service_account.Credentials.from_service_account_file(
        SERVICE_FILE, scopes=SCOPES
    )

    service = build('calendar', 'v3', credentials=creds)

    event = {
        'summary': title,
        'start': {'dateTime': date_time.isoformat(), 'timeZone': 'Asia/Kolkata'},
        'end': {'dateTime': date_time.isoformat(), 'timeZone': 'Asia/Kolkata'},
    }

    service.events().insert(calendarId='primary', body=event).execute()

