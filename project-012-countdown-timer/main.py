import time

def countdown(seconds):
    while seconds > 0:
        print(seconds)
        time.sleep(1)
        seconds -= 1

    print("Time's up!")

print("=== Countdown Timer ===")

seconds = int(input("Enter seconds: "))

countdown(seconds)