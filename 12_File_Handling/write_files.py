# Writing to a Text File
# Mode "w" creates a file or replaces its existing contents.

file_name = "notes.txt"

with open(file_name, "w", encoding="utf-8") as file:
    file.write("Welcome to Core Python Learning!\n")
    file.write("This file was created using Python.\n")

print(f"Data written to {file_name}.")
