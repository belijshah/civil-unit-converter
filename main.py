
from units import (
    LENGTH_UNITS,
    AREA_UNITS,
    VOLUME_UNITS,
    FORCE_UNITS,
    PRESSURE_UNITS,
    DENSITY_UNITS,
    ANGLE_UNITS,
    SPEED_UNITS
)

from converter import (
    convert,
    convert_temperature,
    show_conversion_formula,
    show_temperature_formula
)

from history import add_history, show_history


def get_number():

    while True:
        try:
            return float(input("Enter value: "))

        except ValueError:
            print("Invalid input! Please enter a number.")


def get_precision():

    while True:
        try:
            precision = int(input("Decimal places (0-8): "))

            if 0 <= precision <= 8:
                return precision

            else:
                print("Choose between 0 and 8.")

        except ValueError:
            print("Please enter a valid whole number.")


def validate_value(value, category_name):

    non_negative_categories = [
        "Length",
        "Area",
        "Volume",
        "Density"
    ]

    if category_name in non_negative_categories and value < 0:
        print(f"{category_name} cannot be negative!")
        return False

    return True


categories = {
    "1": ("Length", LENGTH_UNITS),
    "2": ("Area", AREA_UNITS),
    "3": ("Volume", VOLUME_UNITS),
    "4": ("Force", FORCE_UNITS),
    "5": ("Pressure and Stress", PRESSURE_UNITS),
    "6": ("Density", DENSITY_UNITS),
    "7": ("Angle", ANGLE_UNITS),
    "8": ("Speed", SPEED_UNITS),
    "9": ("Temperature", None)
}


while True:

    print("\n" + "=" * 45)
    print(" CIVIL ENGINEERING UNIT CONVERTER")
    print("=" * 45)

    print("\nSELECT A CATEGORY:")

    for number, category in categories.items():
        print(number + ".", category[0])

    print("10. View Conversion History")
    print("11. Exit")

    choice = input("\nEnter your choice: ")

    # View history
    if choice == "10":
        show_history()
        continue

    # Exit program
    elif choice == "11":
        print("Thank you for using Civil Engineering Unit Converter!")
        break

    # Invalid category
    elif choice not in categories:
        print("Invalid category!")
        continue

    category_name, unit_dictionary = categories[choice]

    print("\nSelected:", category_name)

    # Temperature conversion
    if choice == "9":

        value = get_number()

        from_unit = input("From (C/F/K): ").upper()
        to_unit = input("To (C/F/K): ").upper()

        try:
            answer = convert_temperature(value, from_unit, to_unit)

            precision = get_precision()

            print("RESULT:", round(answer, precision))

            record = f"{value} {from_unit} = {round(answer, precision)} {to_unit}"
            add_history(record)

            show_temperature_formula(value, from_unit, to_unit)

        except ValueError as error:
            print("Error:", error)

    # Other unit conversions
    else:

        print("Available units:", ", ".join(unit_dictionary.keys()))

        value = get_number()

        # Validate input value
        if not validate_value(value, category_name):
            continue

        from_unit = input("Convert from: ")
        to_unit = input("Convert to: ")

        if from_unit not in unit_dictionary:
            print("Invalid source unit!")

        elif to_unit not in unit_dictionary:
            print("Invalid target unit!")

        else:
            answer = convert(
                value,
                from_unit,
                to_unit,
                unit_dictionary
            )

            precision = get_precision()

            print("RESULT:", round(answer, precision))

            record = f"{value} {from_unit} = {round(answer, precision)} {to_unit}"
            add_history(record)

            show_conversion_formula(
                value,
                from_unit,
                to_unit,
                unit_dictionary
            )
