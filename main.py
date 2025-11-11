import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def run_file(filename):
    clear()
    try:
        with open(filename, encoding="utf-8") as f:
            code = f.read()
            exec(code, {"__name__": "__main__"})
    except Exception as e:
        print(f"Грешка: {e}")
    input("\nНатисни Enter за връщане в менюто...")

def main():
    while True:
        clear()
        print("=== ГЛАВНО МЕНЮ ===")
        print("1. Guessing Game")
        print("2. Alarm Clock")
        print("3. Изход")

        choice = input("\nИзбери номер: ")

        if choice == "1":
            run_file("guessnumber.py")
        elif choice == "2":
            run_file("alarmclock.py")
        elif choice == "3":
            clear()
            print("Довиждане!")
            break
        else:
            input("Невалиден избор! Натисни Enter...")

if __name__ == "__main__":
    main()
