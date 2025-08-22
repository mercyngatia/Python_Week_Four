# Create a program that reads a file and writes a modified version to a new file.
# Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.

# Ask user for filename only
filename = input("Enter the filename to read: ")

# Use the file name provided by the user
try:
    with open(filename, 'r') as file:
        content = file.read()

    # Modify the content (for example, convert to uppercase)
    modified_content = content.upper()

    # Ask user for new filename
    new_filename = input("Enter the new filename to write: ")
    
    with open(new_filename, 'w') as new_file:
        new_file.write(modified_content)

    # Confirm successful write
    print(f"Modified content written to {new_filename}")
    # Handle other errors
except FileNotFoundError:
    print("Error: The file does not exist.")
except IOError:
    print("Error: The file cannot be read.")