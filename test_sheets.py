import gspread
from google.oauth2.service_account import Credentials

GOOGLE_SHEET_ID = "1LN1wS6DLkKhgKADEXa_LyKkigQlf1b--NbimwmMfFFc"  # id твоей таблицы
SHEET_NAME = "Задача №2"

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
creds = Credentials.from_service_account_file("service_account.json", scopes=SCOPES)
gc = gspread.authorize(creds)

sheet = gc.open_by_key(GOOGLE_SHEET_ID).worksheet(SHEET_NAME)
sheet.append_row(["test@example.com", "2026-06-30 16:05"])

print("OK, записали строку.")