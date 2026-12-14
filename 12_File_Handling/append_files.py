# Appending to a Text File
# Mode "a" adds content to the end without deleting existing content.

file_name = "notes.txt"

with open(file_name, "a", encoding="utf-8") as file:
    file.write("This line was added later.\n")

print(f"New content appended to {file_name}.")
