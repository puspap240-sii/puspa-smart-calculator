from puspa_the_calculator import Calculator

# Start the calculator
calc = Calculator()

print("--- Testing My Calculator Package ---")
print("Addition (15 + 25):", calc.add(15, 25))
print("Subtraction (100 - 45):", calc.subtract(100, 45))
print("Percentage (15% of 200):", calc.percentage(200, 15))
print("Absolute Value of -42:", calc.absolute(-42))

print("\n--- Printing Saved History ---")
calc.print_history()
