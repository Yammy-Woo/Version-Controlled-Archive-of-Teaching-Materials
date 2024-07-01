import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/presentations.readonly",
          "https://www.googleapis.com/auth/drive"]

def setCreds():
    creds = None
    if os.path.exists("utils/setCreds/token.json"):
        creds = Credentials.from_authorized_user_file("utils/setCreds/token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "utils/setCreds/credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)
            
        with open("utils/setCreds/token.json", "w") as token:
            token.write(creds.to_json())
    return creds

if __name__ == "__main__":
  setCreds()