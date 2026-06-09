"""Write tracking rows to Google Sheets using `gspread`.

This helper expects a service account JSON file path provided via the
`GOOGLE_SERVICE_ACCOUNT_JSON` environment variable. The service account must
have edit access to the target sheet.
"""
from typing import Dict, List
import os
import gspread


def get_gspread_client(service_account_json: str = None):
    path = service_account_json or os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON")
    if not path or not os.path.exists(path):
        raise FileNotFoundError("Service account JSON not found. Set GOOGLE_SERVICE_ACCOUNT_JSON to its path.")
    return gspread.service_account(filename=path)


def append_row(sheet_id: str, row: Dict[str, str], sheet_name: str = "Sheet1") -> None:
    """Append a row (dict) to the Google Sheet with id `sheet_id`.

    The row dict's values are appended in insertion order.
    """
    client = get_gspread_client()
    sh = client.open_by_key(sheet_id)
    try:
        worksheet = sh.worksheet(sheet_name)
    except gspread.exceptions.WorksheetNotFound:
        worksheet = sh.add_worksheet(title=sheet_name, rows=1000, cols=20)
    values: List[str] = [str(v) for v in row.values()]
    worksheet.append_row(values)

