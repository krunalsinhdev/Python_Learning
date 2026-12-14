# Working with Binary Files
# Binary mode ("wb", "rb") is used for bytes, such as images and PDFs.
# This example creates and reads a small binary file.

file_name = "sample.bin"
data = bytes([65, 66, 67, 68, 69])

with open(file_name, "wb") as file:
    file.write(data)

with open(file_name, "rb") as file:
    content = file.read()

print("Binary data:", content)
print("Decoded text:", content.decode("utf-8"))
