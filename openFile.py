# Create output.txt with some initial content

with open("output.txt", "w") as file:
    file.write("This is the initial content of output.txt.\n")
    file.write("You can overwrite or append to this later.")
