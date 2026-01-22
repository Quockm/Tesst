from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    credentials_path: str
    spreadsheet_id: str


SHEET_TABS = {
    "students": "Students",
    "courses": "Courses",
    "instructors": "Instructors",
    "vehicles": "Vehicles",
    "enrollments": "Enrollments",
    "lessons": "Lessons",
    "exams": "Exams",
    "payments": "Payments",
    "reports": "Reports",
}


def load_settings() -> Settings:
    credentials_path = os.getenv("GOOGLE_SHEETS_CREDENTIALS", "")
    spreadsheet_id = os.getenv("GOOGLE_SHEETS_SPREADSHEET_ID", "")
    if not credentials_path or not spreadsheet_id:
        raise RuntimeError(
            "Missing GOOGLE_SHEETS_CREDENTIALS or GOOGLE_SHEETS_SPREADSHEET_ID"
        )
    return Settings(credentials_path=credentials_path, spreadsheet_id=spreadsheet_id)
