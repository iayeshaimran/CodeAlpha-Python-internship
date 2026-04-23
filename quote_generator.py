import random

quotes = [
    "Believe in yourself - Unknown",
    "Stay positive, work hard - Unknown",
    "Success is not final - Winston Churchill",
    "Dream big and dare to fail - Norman Vaughan",
    "Do something today that your future self will thank you for – Unknown"
]

while True:
    print("\n--- Random Quote Generator ---")
    print("1. Show Quote")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("\n" + random.choice(quotes))
    elif choice == "2":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")