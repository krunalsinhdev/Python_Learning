# Working with Text Files
# Read a text file line by line and use common file methods.

file_name = "story.txt"

# Create sample content so this example can run independently.
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Python is easy to learn.\n")
    file.write("Practice makes progress.\n")
    file.write("Keep building projects.\n")

with open(file_name, "r", encoding="utf-8") as file:
    print("First line:", file.readline())

    remaining_lines = file.readlines()
    print("Remaining lines:")
    for line in remaining_lines:
        print(line.strip())
