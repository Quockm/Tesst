from __future__ import annotations

from dataclasses import asdict
from typing import Any, Dict, List

import gspread
from google.oauth2.service_account import Credentials

from training_center.config import Settings, SHEET_TABS


class GoogleSheetsRepository:
    def __init__(self, settings: Settings):
        scope = [
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive",
        ]
        credentials = Credentials.from_service_account_file(
            settings.credentials_path, scopes=scope
        )
        self.client = gspread.authorize(credentials)
        self.spreadsheet = self.client.open_by_key(settings.spreadsheet_id)

    def ensure_tabs(self) -> None:
        existing = {sheet.title for sheet in self.spreadsheet.worksheets()}
        for tab_name in SHEET_TABS.values():
            if tab_name not in existing:
                self.spreadsheet.add_worksheet(tab_name, rows=1000, cols=20)

    def append_row(self, tab_key: str, row: Dict[str, Any]) -> None:
        sheet = self.spreadsheet.worksheet(SHEET_TABS[tab_key])
        headers = sheet.row_values(1)
        if not headers:
            headers = list(row.keys())
            sheet.append_row(headers)
        row_values = [row.get(header, "") for header in headers]
        sheet.append_row(row_values)

    def get_all(self, tab_key: str) -> List[Dict[str, Any]]:
        sheet = self.spreadsheet.worksheet(SHEET_TABS[tab_key])
        return sheet.get_all_records()

    def update_status(self, tab_key: str, record_id_key: str, record_id: str, status: str) -> None:
        sheet = self.spreadsheet.worksheet(SHEET_TABS[tab_key])
        records = sheet.get_all_records()
        for idx, record in enumerate(records, start=2):
            if str(record.get(record_id_key)) == record_id:
                status_col = list(record.keys()).index("status") + 1
                sheet.update_cell(idx, status_col, status)
                break


class RepositoryAdapter:
    def __init__(self, repository: GoogleSheetsRepository):
        self.repository = repository

    def save(self, tab_key: str, obj: Any) -> None:
        payload = asdict(obj)
        self.repository.append_row(tab_key, payload)

    def all(self, tab_key: str) -> List[Dict[str, Any]]:
        return self.repository.get_all(tab_key)

    def update_status(self, tab_key: str, record_id_key: str, record_id: str, status: str) -> None:
        self.repository.update_status(tab_key, record_id_key, record_id, status)
