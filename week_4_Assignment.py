input_filename = input("Enter input file name: ")
output_filename = input("Enter output file name: ")

try:
    # Read content from input file
    with open(input_filename, 'r') as input_file:
        content = input_file.read()
    
    # Modify content (convert to uppercase)
    modified_content = content.upper()
    
    # Write modified content to output file
    with open(output_filename, 'w') as output_file:
        output_file.write(modified_content)
    
    print(f"File successfully modified and saved as '{output_filename}'")

except FileNotFoundError:
    print(f"Error: The file '{input_filename}' was not found.")
except Exception as e:
    print(f"An error occurred: {str(e)}")
