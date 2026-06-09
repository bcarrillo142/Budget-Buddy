# Budget Buddy

Budget Buddy is een Python-applicatie waarmee gebruikers inkomsten en uitgaven kunnen beheren, analyseren en visualiseren. Het project is ontwikkeld voor het vak Python Advanced.

## Functionaliteiten

* Transacties toevoegen
* Transacties wijzigen
* Financieel overzicht bekijken
* Uitgaven per categorie analyseren
* CSV-bestanden importeren
* Grafieken genereren met Matplotlib
* Gegevens opslaan in JSON-formaat

## Gebruikte technieken

### Python Advanced

Dit project maakt gebruik van verschillende onderwerpen uit de Python Advanced module:

* Object Oriented Programming (OOP)
* Error Handling (try/except)
* Werken met modules
* Bestandsverwerking (JSON en CSV)
* Unit Testing
* Externe libraries

### Libraries

* matplotlib
* json
* csv
* unittest / pytest

## Projectstructuur

```text
budget_tracker_app/
│
├── main.py
├── analyzer.py
├── charts.py
├── models.py
├── storage.py
├── requirements.txt
│
├── data/
│   └── transactions.json
│
├── tests/
│   ├── test_analyzer.py
│   └── test_storage.py
│
├── documentatie
│   ├── BudgetBuddyLogo.png
│   ├── BudgetBuddySchets.png
│   └── Conceptdocument_Budget_Buddy.docx
│
└── README.md
```

## Installatie

Clone de repository:

```bash
git clone 'https://gitlabsrv05.stichtingpraktijkleren.nl/barbara.carrillorivas/budget-buddy.git'
```

Ga naar de projectmap:

```bash
cd budget_tracker_app
```

Installeer de vereiste packages:

```bash
pip install -r requirements.txt
```

## Applicatie starten

Start de applicatie met:

```bash
python main.py
```

## Menu

```text
1. Transactie toevoegen
2. Transactie wijzigen
3. Overzicht tonen
4. Uitgaven per categorie tonen
5. CSV importeren
6. Grafiek maken
7. Afsluiten
```

## Tests uitvoeren

Met unittest:

```bash
python -m unittest discover
```

Of met pytest:

```bash
pytest
```

## Voorbeeld

### Inkomen toevoegen

```text
Datum: 2025-06-01
Categorie: Salaris
Omschrijving: Juni salaris
Bedrag: 2500
```

### Uitgave toevoegen

```text
Datum: 2025-06-02
Categorie: Boodschappen
Omschrijving: Albert Heijn
Bedrag: -45.50
```

## Toekomstige uitbreidingen

* GUI met Tkinter of CustomTkinter
* Export naar Excel
* Maandrapportages
* Budgetwaarschuwingen
* Inlogfunctionaliteit

## Auteur

Naam: Barbara

Opleiding: Software Development

Vak: Python Advanced
