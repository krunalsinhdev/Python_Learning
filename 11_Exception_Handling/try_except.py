# Basic try-except
# Handle an error so the program does not crash unexpectedly.

try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("100 divided by", number, "=", result)

except ValueError:
    print("Invalid input! Please enter a whole number.")

except ZeroDivisionError:
    print("You cannot divide by zero.")

print("Program continues...")
