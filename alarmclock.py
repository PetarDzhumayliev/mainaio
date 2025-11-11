import time

def alarm_clock():
    try:
        my_time = int(input("Напиши време във секунди: "))
    except ValueError:
        print("Моля, въведи число!")
        time.sleep(1.5)
        return

    for x in range(my_time, 0, -1):
        seconds = x % 60
        minutes = int(x / 60) % 60
        hours = int(x / 3600)
        print(f"{hours}:{minutes:02}:{seconds:02}")
        time.sleep(1)

    print("Времето изтече!")
    time.sleep(2)

if __name__ == "__main__":
    alarm_clock()
