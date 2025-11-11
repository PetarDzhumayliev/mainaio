import random
import time

def guess_number():
    while True:
        numb = random.randint(1, 10)
        print("\nДобре дошъл в играта!")

        while True:
            try:
                x = int(input("Въведи число (1–10): "))
            except ValueError:
                print("Въведи цяло число!")
                continue

            if x > 10:
                print("Опитай пак!")
                break

            if x < 1:
                print("Няма как!")
                continue

            if x > numb:
                print("Много е голямо!")
            elif x < numb:
                print("Много е малко!")
            else:
                print("Позна! Числото беше", numb)
                break

        restart = input("Ще опиташ ли пак? (да/не): ").lower()
        if restart != "да":
            print("Връщам те в менюто...")
            time.sleep(1.5)
            return

if __name__ == "__main__":
    guess_number()
