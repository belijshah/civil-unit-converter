
import os

HISTORY_FILE = "data/conversion_history.txt"


def add_history(record):

    # Open the file in append mode
    with open(HISTORY_FILE, "a") as file:
        file.write(record + "\n")


def show_history():

    # Check whether the file exists
    if not os.path.exists(HISTORY_FILE):
        print("No conversion history yet!")
        return

    # Read previous conversions
    with open(HISTORY_FILE, "r") as file:
        records = file.readlines()

    if not records:
        print("No conversion history yet!")

    else:
        print("\n--- CONVERSION HISTORY ---")

        for number, record in enumerate(records, start=1):
            print(number, ".", record.strip())
