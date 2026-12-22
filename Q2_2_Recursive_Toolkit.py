# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 2 | Question: 2.2
operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return f"Hello, {name}"

def show_details(*, course, level):
    return f"Course: {course}, Level: {level}"

def run_pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    squared = list(map(lambda x: x ** 2, evens))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    return clean, evens, squared, discounted

while True:
    print("\n1 Fibonacci  2 Factorial  3 Recursive list sum  4 Binary search")
    print("5 Function arguments/scope  6 Data pipeline  0 Exit")
    choice = input("Choose: ")
    operations += 1
    try:
        if choice == "1":
            n = int(input("Enter n (0-20): "))
            if not 0 <= n <= 20: raise ValueError("Enter a value from 0 to 20.")
            print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            print("Factorial:", factorial(int(input("Enter number: "))))
        elif choice == "3":
            nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(nums))
        elif choice == "4":
            nums = sorted(map(int, input("Enter sorted numbers: ").split()))
            target = int(input("Target: "))
            print("Index:", binary_search(nums, target))
        elif choice == "5":
            print(greet())
            print(greet("Payal"))
            print(show_details(course="Python", level="Beginner"))
            print("Local/global scope example: operations is global; function variables are local.")
        elif choice == "6":
            nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
            clean, evens, squared, discounted = run_pipeline(nums)
            print("Clean:", clean, "Evens:", evens, "Squared:", squared, "10% discounted:", discounted)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")
    except (ValueError, RecursionError) as error:
        print("Error:", error)

print("Total menu operations:", operations)
