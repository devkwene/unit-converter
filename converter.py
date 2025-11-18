import json
import os

HISTORY_FILE = "unit_history.txt"

def save_history(entry):
    with open(HISTORY_FILE, "a") as f:
        f.write(entry + "\n")

# ------------------ UNIT CONVERSION TABLES ------------------ #

length_units = {
    "m": 1,
    "km": 1000,
    "cm": 0.01,
    "mm": 0.001,
    "mile": 1609.34,
    "yard": 0.9144,
    "foot": 0.3048,
    "inch": 0.0254
}

weight_units = {
    "kg": 1,
    "g": 0.001,
    "mg": 0.000001,
    "lb": 0.453592,
    "oz": 0.0283495
}

speed_units = {
    "m/s": 1,
    "km/h": 0.277778,
    "mph": 0.44704,
}

time_units = {
    "sec": 1,
    "min": 60,
    "hr": 3600,
    "day": 86400,
}

volume_units = {
    "L": 1,
    "mL": 0.001,
    "gallon": 3.78541,
    "cup": 0.24,
}

# ------------------ TEMPERATURE HANDLER ------------------ #

def convert_temperature(value, from_unit, to_unit):
    if from_unit == "C":
        if to_unit == "F": return (value * 9/5) + 32
        if to_unit == "K": return value + 273.15
    if from_unit == "F":
        if to_unit == "C": return (value - 32) * 5/9
        if to_unit == "K": return (value - 32) * 5/9 + 273.15
    if from_unit == "K":
        if to_unit == "C": return value - 273.15
        if to_unit == "F": return (value - 273.15) * 9/5 + 32
    return None

# ------------------ GENERIC CONVERTER ------------------ #

def convert(value, from_unit, to_unit, table):
    if from_unit not in table or to_unit not in table:
        return None
    base = value * table[from_unit]       # Convert to base unit
    result = base / table[to_unit]        # Convert to target
    return result

# ------------------ MAIN MENU ------------------ #

def show_units(table):
    print("\nAvailable units:")
    print(", ".join(table.keys()))
    print()

def unit_conversion_flow(table, category):
    print(f"\n=== {category.upper()} CONVERTER ===")
    show_units(table)

    try:
        value = float(input("Enter value: "))
    except ValueError:
        print("Invalid number.")
        return

    from_unit = input("From unit: ").strip()
    to_unit = input("To unit: ").strip()

    result = convert(value, from_unit, to_unit, table)

    if result is None:
        print("\n❌ Invalid units.\n")
        return

    print(f"\n{value} {from_unit} = {round(result, 4)} {to_unit}\n")
    save_history(f"{value} {from_unit} → {round(result,4)} {to_unit}")

def multiple_conversion(table, category):
    print(f"\n=== MULTIPLE {category.upper()} CONVERSIONS ===")
    show_units(table)

    values = input("Enter values separated by commas: ").split(",")

    try:
        nums = [float(v.strip()) for v in values]
    except ValueError:
        print("Invalid values.")
        return

    from_unit = input("From unit: ").strip()
    to_unit = input("To unit: ").strip()

    print("\nResults:")
    for v in nums:
        res = convert(v, from_unit, to_unit, table)
        if res is not None:
            print(f"{v} {from_unit} = {round(res, 4)} {to_unit}")
            save_history(f"{v} {from_unit} → {round(res,4)} {to_unit}")
        else:
            print(f"Invalid unit: {from_unit} or {to_unit}")

# ------------------ MAIN APPLICATION ------------------ #

def main():
    print("🔄 ADVANCED PYTHON UNIT CONVERTER 🔄")

    while True:
        print("\nMenu:")
        print("1. Length")
        print("2. Weight")
        print("3. Temperature")
        print("4. Speed")
        print("5. Time")
        print("6. Volume")
        print("7. Multiple values")
        print("8. Exit")

        choice = input("\nEnter choice (1–8): ").strip()

        if choice == "1":
            unit_conversion_flow(length_units, "Length")
        elif choice == "2":
            unit_conversion_flow(weight_units, "Weight")
        elif choice == "3":
            print("\nAvailable units: C, F, K")
            try:
                value = float(input("Enter temperature: "))
            except ValueError:
                print("Invalid number.")
                continue
            f = input("From unit: ").upper()
            t = input("To unit: ").upper()
            result = convert_temperature(value, f, t)
            if result is not None:
                print(f"\n{value}{f} = {round(result, 4)}{t}\n")
                save_history(f"{value}{f} → {round(result,4)}{t}")
            else:
                print("Invalid temperature units.")
        elif choice == "4":
            unit_conversion_flow(speed_units, "Speed")
        elif choice == "5":
            unit_conversion_flow(time_units, "Time")
        elif choice == "6":
            unit_conversion_flow(volume_units, "Volume")
        elif choice == "7":
            print("\n1. Length  2. Weight  3. Speed  4. Time  5. Volume")
            sub = input("Select type: ").strip()
            if sub == "1": multiple_conversion(length_units, "Length")
            elif sub == "2": multiple_conversion(weight_units, "Weight")
            elif sub == "3": multiple_conversion(speed_units, "Speed")
            elif sub == "4": multiple_conversion(time_units, "Time")
            elif sub == "5": multiple_conversion(volume_units, "Volume")
            else:
                print("Invalid option.")
        elif choice == "8":
            print("\nGoodbye!\n")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
