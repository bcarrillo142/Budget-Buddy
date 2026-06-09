from dataclasses import dataclass
from datetime import datetime


@dataclass
class Transaction:
    """Een inkomsten- of uitgavenregel."""
    date: str
    category: str
    description: str
    amount: float

    def __post_init__(self) -> None:
        if not self.category.strip():
            raise ValueError("Categorie mag niet leeg zijn.")
        if not self.description.strip():
            raise ValueError("Omschrijving mag niet leeg zijn.")
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError("Datum moet in formaat YYYY-MM-DD zijn.") from exc

    @property
    def type(self) -> str:
        return "inkomst" if self.amount >= 0 else "uitgave"
