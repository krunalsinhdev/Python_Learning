# Handling Multiple Exceptions
# Different except blocks handle different types of errors.

try:
    numbers = [10, 20, 30]
    index = int(input("Enter an index (0 to 2): "))
    divisor = int(input("Enter a divisor: "))

    result = numbers[index] / divisor
    print("Result:", result)

except ValueError:
    print("Please enter valid integers.")

except IndexError:
    print("Index out of range. Choose 0, 1, or 2.")

except ZeroDivisionError:
    print("A number cannot be divided by zero.")

except Exception as error:
    print("Unexpected error:", error)
