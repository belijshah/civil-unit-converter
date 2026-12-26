def convert(value, from_unit, to_unit, unit_dictionary):

    # Convert input into the base unit
    base_value = value * unit_dictionary[from_unit]

    # Convert base unit into target unit
    result = base_value / unit_dictionary[to_unit]

    return result
def convert_temperature(value, from_unit, to_unit):

    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    if from_unit not in ["C", "F", "K"]:
        raise ValueError("Invalid source temperature unit")

    if to_unit not in ["C", "F", "K"]:
        raise ValueError("Invalid target temperature unit")

    # Convert to Celsius

    if from_unit == "C":
        celsius = value

    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9

    else:
        celsius = value - 273.15

    if celsius < -273.15:
        raise ValueError("Temperature cannot be below absolute zero")

    # Convert to target unit

    if to_unit == "C":
        return celsius

    elif to_unit == "F":
        return (celsius * 9 / 5) + 32

    else:
        return celsius + 273.15
    
def show_conversion_formula(value, from_unit, to_unit, unit_dictionary):

    source_factor = unit_dictionary[from_unit]
    target_factor = unit_dictionary[to_unit]

    base_value = value * source_factor

    print("\n--- CONVERSION DETAILS ---")

    print("Formula:")
    print("Result = (Input × Source factor) / Target factor")

    print("\nCalculation:")

    print(
        f"Result = ({value} × {source_factor}) / {target_factor}"
    )

    print(f"Result = {base_value / target_factor} {to_unit}")


def show_temperature_formula(value, from_unit, to_unit):

    from_unit = from_unit.upper()
    to_unit = to_unit.upper()

    print("\n--- TEMPERATURE CONVERSION DETAILS ---")

    if from_unit == "C":
        celsius = value
        print(f"Celsius = {value}")

    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
        print(f"Celsius = ({value} - 32) × 5/9")

    else:
        celsius = value - 273.15
        print(f"Celsius = {value} - 273.15")

    if to_unit == "C":
        print(f"Result = {celsius} °C")

    elif to_unit == "F":
        print(f"Fahrenheit = ({celsius} × 9/5) + 32")
        print(f"Result = {(celsius * 9/5) + 32} °F")

    else:
        print(f"Kelvin = {celsius} + 273.15")
        print(f"Result = {celsius + 273.15} K")
show_temperature_formula(4, "C", "F")