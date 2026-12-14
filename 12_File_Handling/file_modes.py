# Python File Modes
# Common modes:
# "r"  = read (file must exist)
# "w"  = write (creates or overwrites)
# "a"  = append (creates or adds to end)
# "x"  = create (fails if file already exists)
# "b"  = binary mode, e.g. "rb" or "wb"
# "r+" = read and write

from pathlib import Path

file_path = Path("mode_demo.txt")

# "x" creates a new file only if it does not already exist.
try:
    with open(file_path, "x", encoding="utf-8") as file:
        file.write("Created using x mode.\n")
    print("New file created.")

except FileExistsError:
    print("The file already exists; x mode did not overwrite it.")

# "r+" reads and writes. Move the cursor to the end before writing.
with open(file_path, "r+", encoding="utf-8") as file:
    existing_content = file.read()
    file.seek(0, 2)
    file.write("Added using r+ mode.\n")

print("Original content was:")
print(existing_content)
