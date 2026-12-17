from pathlib import Path

from discount_app.models import OrderResult


class HistoryStorage:
    def __init__(self, file_path: Path | str = Path("history.txt")) -> None:
        self.file_path = Path(file_path)

    def save_result(self, result: OrderResult) -> str:
        summary = result.format_summary()
        with self.file_path.open("a", encoding="utf-8") as file:
            file.write(summary + "\n")
        return summary

    def read_history(self) -> str:
        if not self.file_path.exists():
            return ""
        with self.file_path.open("r", encoding="utf-8") as file:
            return file.read()
