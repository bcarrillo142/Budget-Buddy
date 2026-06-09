from analyzer import BudgetAnalyzer
from charts import create_expense_chart
from models import Transaction
from storage import TransactionStorage


class BudgetApp:
    def __init__(self) -> None:
        self.storage = TransactionStorage()
        self.transactions = self.storage.load()

    def run(self) -> None:
        while True:
            print("\n=== Budget Buddy ===")
            print("1. Transactie toevoegen")
            print("2. Transactie wijzigen")
            print("3. Overzicht tonen")
            print("4. Uitgaven per categorie tonen")
            print("5. CSV importeren")
            print("6. Grafiek maken")
            print("7. Afsluiten")
            choice = input("Kies een optie: ").strip()

            try:
                if choice == "1":
                    self.add_transaction()
                elif choice == "2":
                    self.edit_transaction()
                elif choice == "3":
                    self.show_summary()
                elif choice == "4":
                    self.show_categories()
                elif choice == "5":
                    self.import_csv()
                elif choice == "6":
                    self.make_chart()
                elif choice == "7":
                    self.storage.save(self.transactions)
                    print("Data opgeslagen. Tot ziens!")
                    break
                else:
                    print("Ongeldige keuze.")
            except Exception as exc:  # centrale error handling voor gebruikersinput
                print(f"Fout: {exc}")

    def add_transaction(self) -> None:
        date = input("Datum (YYYY-MM-DD): ").strip()
        category = input("Categorie: ").strip()
        description = input("Omschrijving: ").strip()
        amount = float(input("Bedrag, negatief voor uitgave: ").replace(",", "."))
        self.transactions.append(Transaction(date, category, description, amount))
        self.storage.save(self.transactions)
        print("Transactie toegevoegd.")

    def edit_transaction(self) -> None:
        if not self.transactions:
            print("Er zijn nog geen transacties om te wijzigen.")
            return

        print("\n=== Transacties ===")
        for index, transaction in enumerate(self.transactions, start=1):
            print(
                f"{index}. {transaction.date} | "
                f"{transaction.category} | "
                f"{transaction.description} | "
                f"€{transaction.amount:.2f}"
            )

        choice = int(input("Welke transactie wil je wijzigen? Nummer: "))

        if choice < 1 or choice > len(self.transactions):
            print("Ongeldig nummer.")
            return

        transaction = self.transactions[choice - 1]

        print("Laat een veld leeg als je het niet wilt wijzigen.")

        new_date = input(f"Nieuwe datum ({transaction.date}): ").strip()
        new_category = input(f"Nieuwe categorie ({transaction.category}): ").strip()
        new_description = input(f"Nieuwe omschrijving ({transaction.description}): ").strip()
        new_amount = input(f"Nieuw bedrag ({transaction.amount}): ").strip()

        if new_date:
            transaction.date = new_date

        if new_category:
            transaction.category = new_category

        if new_description:
            transaction.description = new_description

        if new_amount:
            transaction.amount = float(new_amount.replace(",", "."))

        self.storage.save(self.transactions)
        print("Transactie gewijzigd.")

    def show_summary(self) -> None:
        analyzer = BudgetAnalyzer(self.transactions)
        for line in analyzer.summary_lines():
            print(line)

    def show_categories(self) -> None:
        analyzer = BudgetAnalyzer(self.transactions)
        categories = analyzer.expenses_by_category()
        if not categories:
            print("Nog geen uitgaven gevonden.")
            return
        for category, amount in categories.items():
            print(f"{category}: €{amount:.2f}")

    def import_csv(self) -> None:
        path = input("Pad naar CSV-bestand: ").strip()
        imported = self.storage.import_csv(path)
        self.transactions.extend(imported)
        self.storage.save(self.transactions)
        print(f"{len(imported)} transacties geïmporteerd.")

    def make_chart(self) -> None:
        analyzer = BudgetAnalyzer(self.transactions)
        output = create_expense_chart(analyzer)
        print(f"Grafiek opgeslagen als: {output}")


if __name__ == "__main__":
    BudgetApp().run()
