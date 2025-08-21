# file_rw.py

# Read content from input file
with open("input.txt", "r") as f:
    content = f.read()

# Modify content (example: make it uppercase)
modified = content.upper()

# Write to new file
with open("output.txt", "w") as f:
    f.write(modified)

print("File has been read and modified successfully!")
