import csv
import json
from pathlib import Path
from typing import Iterable

from models import Transaction


class TransactionStorage:
    def __init__(self, data_file: str = "data/transactions.json") -> None:
        self.data_file = Path(data_file)
        self.data_file.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> list[Transaction]:
        if not self.data_file.exists():
            return []
        try:
            data = json.loads(self.data_file.read_text(encoding="utf-8"))
            return [Transaction(**item) for item in data]
        except (json.JSONDecodeError, TypeError, ValueError) as exc:
            raise RuntimeError(f"Kan data niet laden: {exc}") from exc

    def save(self, transactions: Iterable[Transaction]) -> None:
        data = [transaction.__dict__ for transaction in transactions]
        self.data_file.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def import_csv(self, csv_file: str) -> list[Transaction]:
        path = Path(csv_file)
        if not path.exists():
            raise FileNotFoundError(f"CSV-bestand niet gevonden: {csv_file}")

        imported: list[Transaction] = []
        with path.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            required = {"date", "category", "description", "amount"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError("CSV moet kolommen date, category, description en amount hebben.")
            for row in reader:
                imported.append(
                    Transaction(
                        date=row["date"],
                        category=row["category"],
                        description=row["description"],
                        amount=float(row["amount"]),
                    )
                )
        return imported
