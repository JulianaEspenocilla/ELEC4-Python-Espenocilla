# Name: Juliana Marie D. Espenocilla
# Section: 4-BSIT C
# Activity: P6 - Recursion Toolkit
# Date: December 2026


# Base Case: n == 0
# Recursive Call: n * factorial(n - 1)
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base Case: n <= 1
# Recursive Call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base Case: n == 1
# Recursive Call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 1:
        return 1
    return n + sum_numbers(n - 1)


# Base Case: empty list
# Recursive Call: search(remaining items)
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


while True:

    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum Numbers")
    print("4. Search")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        num = int(input("Enter a number: "))
        print("Factorial:", factorial(num))

    elif choice == "2":

        num = int(input("Enter number of terms: "))

        print("Fibonacci Sequence:")

        for i in range(num):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "3":

        num = int(input("Enter a number: "))
        print("Sum:", sum_numbers(num))

    elif choice == "4":

        items = [10, 20, 30, 40, 50]

        target = int(input("Enter number to search: "))

        if search(items, target):
            print("True")
        else:
            print("False")

    elif choice == "5":

        print("Program Ended")
        break

    else:
        print("Invalid choice")