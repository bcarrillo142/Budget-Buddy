# Budget Buddy

Budget Buddy is een Python console-app waarmee je inkomsten en uitgaven kunt bijhouden, CSV-bestanden kunt importeren en een grafiek kunt maken van uitgaven per categorie.

## Installatie in VS Code

1. Open deze map in VS Code.
2. Maak een virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activeer de virtual environment:
   - Windows: `.venv\\Scripts\\activate`
   - macOS/Linux: `source .venv/bin/activate`
4. Installeer dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start de app:
   ```bash
   python main.py
   ```
6. Tests uitvoeren:
   ```bash
   pytest
   ```

## CSV-formaat

Gebruik deze kolommen:

```csv
date,category,description,amount
2026-06-01,Eten,Lunch,-12.50
2026-06-02,Werk,Salaris,1200
```
