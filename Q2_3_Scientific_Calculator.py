# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, a, b=None):
    if choice == "1": return a + b
    if choice == "2": return a - b
    if choice == "3": return a * b
    if choice == "4": return a / b
    if choice == "5": return a ** b
    if choice == "6":
        if a < 0: raise NegativeSqrtError("Square root of a negative number is not allowed.")
        return math.sqrt(a)
    if choice == "7":
        if a <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if choice == "8": return math.sin(math.radians(a))
    if choice == "9": return math.cos(math.radians(a))
    raise ValueError("Invalid menu choice.")

while True:
    print("\n1 Add 2 Subtract 3 Multiply 4 Divide 5 Power")
    print("6 Square root 7 Natural log 8 Sine 9 Cosine 0 Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break
    try:
        a = float(input("Enter first value: "))
        b = None
        if choice in {"1", "2", "3", "4", "5"}:
            b = float(input("Enter second value: "))
        result = calculate(choice, a, b)
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except (ValueError, NegativeSqrtError) as error:
        print("Error:", error)
    except OverflowError:
        print("Error: Result is too large.")
    else:
        print("Result:", result)
        history.append((choice, a, b, result))
    finally:
        print("Audit: Calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
