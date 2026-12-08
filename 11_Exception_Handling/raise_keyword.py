# raise Keyword
# raise is used to trigger an exception deliberately.

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age < 18:
        raise ValueError("You must be at least 18 years old.")
    print("Access granted.")

try:
    user_age = int(input("Enter your age: "))
    check_age(user_age)

except ValueError as error:
    print("Error:", error)
