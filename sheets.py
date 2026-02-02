import gspread
from google.oauth2.service_account import Credentials
from datetime import datetime
from config import Config

scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

creds = Credentials.from_service_account_file(
    Config.GOOGLE_SHEETS_CREDENTIALS, scopes=scopes
)

client = gspread.authorize(creds)
spreadsheet = client.open_by_key(Config.SPREADSHEET_ID)

try:
    worksheet = spreadsheet.worksheet(Config.WORKSHEET_NAME)
except:
    worksheet = spreadsheet.add_worksheet(
        title=Config.WORKSHEET_NAME, rows=1000, cols=6
    )
    worksheet.append_row(Config.COLUMNS)


# ===== FUNÇÕES =====
def get_registros():
    return worksheet.get_all_records()


def adicionar_registro(nome, descricao, valor):

    worksheet.append_row(
        [datetime.now().strftime("%d/%m/%Y"), nome, descricao, valor, "Pendente", ""]
    )


def pagar_registro(id):

    row = id + 2
    worksheet.update_cell(row, 5, "Pago")
    worksheet.update_cell(row, 6, datetime.now().strftime("%d/%m/%Y"))


def excluir_registro(id):
    worksheet.delete_rows(id + 2)
