# try, except, else, and finally
# else runs only when no exception occurs.
# finally runs whether an exception occurs or not.

try:
    number = int(input("Enter a number: "))
    result = 50 / number

except ValueError:
    print("Please enter a valid integer.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Division successful!")
    print("Result:", result)

finally:
    print("This block always runs.")
