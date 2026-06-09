"""Gmail reader using Gmail API (OAuth).

This module provides a small, safe wrapper to list and fetch messages. It uses
the installed app OAuth flow. Place your `credentials.json` (Google OAuth
client) at the repository root and run the first-time flow to create `token.json`.

See README.md for setup instructions.
"""
from typing import List, Dict, Optional
import os
import base64
import json
import email

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# If modifying these scopes, delete token.json.
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
]


def get_gmail_service(credentials_path: str = "credentials.json", token_path: str = "token.json"):
    creds = None
    if os.path.exists(token_path):
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
    # If there are no (valid) credentials, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(credentials_path):
                raise FileNotFoundError(f"Credentials not found at {credentials_path}. See README.")
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(token_path, "w", encoding="utf-8") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)
    return service


def list_messages(query: Optional[str] = None, max_results: int = 50, service=None) -> List[Dict]:
    """List message IDs matching `query`. Returns list of {'id': ...} dicts."""
    svc = service or get_gmail_service()
    res = svc.users().messages().list(userId="me", q=query, maxResults=max_results).execute()
    messages = res.get("messages", [])
    return messages


def get_message(message_id: str, service=None) -> Dict:
    """Fetch a message and return a dict with `id`, `subject`, and `body` (plain text).

    Note: message body decoding is best-effort and may not cover all encodings.
    """
    svc = service or get_gmail_service()
    msg = svc.users().messages().get(userId="me", id=message_id, format="raw").execute()
    raw = base64.urlsafe_b64decode(msg["raw"].encode("utf-8"))
    parsed = email.message_from_bytes(raw)
    subject = parsed.get("Subject", "")
    body = ""
    if parsed.is_multipart():
        for part in parsed.walk():
            ctype = part.get_content_type()
            if ctype == "text/plain":
                try:
                    body = part.get_payload(decode=True).decode(part.get_content_charset("utf-8"), errors="replace")
                    break
                except Exception:
                    continue
    else:
        try:
            body = parsed.get_payload(decode=True).decode(parsed.get_content_charset("utf-8"), errors="replace")
        except Exception:
            body = parsed.get_payload()

    return {"id": message_id, "subject": subject, "body": body}


def fetch_job_alert_messages(query: Optional[str] = "subject:(job OR opening OR hiring) OR """ : Optional[str] = "subject:(job OR opening OR hiring) OR (label:job-alert)" , limit: int = 50) -> List[Dict]:
    """High-level helper: list recent messages matching query and return fetched messages.

    Default query looks for typical job-related subjects or a `job-alert` label.
    """
    def fetch_job_alert_messages(query: Optional[str] = None, limit: int = 50) -> List[Dict]:
        """High-level helper: list recent messages matching query and return fetched messages.

        Default query looks for typical job-related subjects or a `job-alert` label.
        """
        if query is None:
            query = "subject:(job OR opening OR hiring) OR label:job-alert"
        svc = get_gmail_service()
        msgs = list_messages(query=query, max_results=limit, service=svc)
    results = []
    for m in msgs:
        try:
            results.append(get_message(m["id"], service=svc))
        except Exception:
            continue
    return results

