# Išlaidų Sekimo Sistema (Expense Tracker)

## 1. Įvadas

Šis projektas yra paprasta išlaidų sekimo programa, sukurta naudojant
Python ir objektinio programavimo (OOP) principus.

### Kas yra ši programa?

Programa leidžia vartotojui: - Pridėti išlaidas\
- Peržiūrėti visas išlaidas\
- Apskaičiuoti bendrą sumą\
- Išsaugoti duomenis į failą\
- Nuskaityti duomenis iš failo

### Kaip paleisti programą?

python main.py

### Kaip naudotis programa?

-   Pasirinkti veiksmą iš meniu (1--5)\
-   Įvesti išlaidos pavadinimą ir sumą\
-   Išsaugoti arba nuskaityti duomenis

## 2. Analizė

Programa įgyvendina: - add_expense() - show_expenses() -
save_to_file() - load_from_file()

### OOP principai

-   Inkapsuliacija
-   Abstrakcija
-   Paveldėjimas
-   Polimorfizmas

### Dizaino šablonas

Singleton -- viena ExpenseTracker instancija

### Kompozicija

ExpenseTracker saugo Expense objektų sąrašą

### Failai

Naudojamas CSV formatas

### Testavimas

Naudojamas unittest

## 3. Rezultatai

-   Programa veikia
-   Duomenys saugomi faile
-   OOP pritaikytas

## 4. Išvados

Programa įgyvendina visus reikalavimus.

### Ateityje:

-   Kategorijos
-   GUI
-   Keli vartotojai

## 5. Testai

python -m unittest test_expense.py
