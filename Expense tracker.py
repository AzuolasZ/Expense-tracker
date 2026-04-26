import csv
import os

# ========== MODEL ==========
class Expense:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

    def __str__(self):
        return f"{self.name:<20} | {self.amount:>8.2f} €"


# ========== LOGIC ==========
class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, name, amount):
        self.expenses.append(Expense(name, amount))

    def show_expenses(self):
        if not self.expenses:
            print("\nNera islaidu.\n")
            return

        print("\n--- ISLAIDU SARASAS ---")
        print(f"{'Pavadinimas':<20} | {'Suma':>8}")
        print("-" * 32)

        total = 0
        for e in self.expenses:
            print(e)
            total += e.amount

        print("-" * 32)
        print(f"{'Viso':<20} | {total:>8.2f} €\n")

    def save_to_file(self, filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            for e in self.expenses:
                writer.writerow([e.name, e.amount])
        print("Issaugota!")

    def load_from_file(self, filename):
        if not os.path.exists(filename):
            print("Failas nerastas")
            return

        with open(filename, "r") as file:
            reader = csv.reader(file)
            self.expenses.clear()
            for row in reader:
                name, amount = row
                self.add_expense(name, float(amount))

        print("Duomenys uzkrauti!")


# ========== UI ==========
def print_menu():
    print("=" * 35)
    print("     EXPENSE TRACKER")
    print("=" * 35)
    print("1. Prideti islaida")
    print("2. Rodyti islaidas")
    print("3. Issaugoti i faila")
    print("4. Nuskaityti is failo")
    print("5. Iseiti")
    print("=" * 35)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    tracker = ExpenseTracker()

    while True:
        clear()
        print_menu()

        choice = input("Pasirink: ")

        if choice == "1":
            name = input("Pavadinimas: ")
            try:
                amount = float(input("Suma: "))
                tracker.add_expense(name, amount)
                print("Prideta!")
            except:
                print("Bloga suma")

            input("Spausk Enter...")

        elif choice == "2":
            clear()
            tracker.show_expenses()
            input("Spausk Enter...")

        elif choice == "3":
            tracker.save_to_file("expenses.csv")
            input("Spausk Enter...")

        elif choice == "4":
            tracker.load_from_file("expenses.csv")
            input("Spausk Enter...")

        elif choice == "5":
            print("Iki!")
            break

        else:
            print("Blogas pasirinkimas")
            input("Spausk Enter...")


if __name__ == "__main__":
    main()