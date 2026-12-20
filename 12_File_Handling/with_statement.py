# The with Statement
# The with statement closes the file automatically, even if an error occurs.

file_name = "with_example.txt"

with open(file_name, "w", encoding="utf-8") as file:
    file.write("The with statement manages this file safely.\n")

with open(file_name, "r", encoding="utf-8") as file:
    print(file.read())

print("The file is automatically closed after each with block.")
