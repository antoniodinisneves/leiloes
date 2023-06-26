# Open the text file in read mode
with open('url.txt', 'r') as file:
    # Read all lines from the file
    lines = file.readlines()

# Modify the lines as needed
modified_lines = []
for line in lines:
    modified_line = 'https://www.e-leiloes.pt/' + line

    modified_lines.append(modified_line)

# Open the same file in write mode and write the updated lines
with open('url.txt', 'w') as file:
    # Write the modified lines to the file
    file.writelines(modified_lines)