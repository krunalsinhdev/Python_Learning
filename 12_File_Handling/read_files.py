# Reading a Text File
# Open a file in read mode ("r") and read its contents.

file_name = "sample.txt"

try:
    with open(file_name, "r", encoding="utf-8") as file:
        content = file.read()
        print("File contents:")
        print(content)

except FileNotFoundError:
    print(f"{file_name} was not found. Create it first.")
