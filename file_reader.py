# =============================================================================
# Program: File Reader with Error Handling
# Description: This program reads a text file and handles errors gracefully
#              if the file does not exist.
# Module: Files, Exceptions, and Errors in Python
# =============================================================================

def main():
    """
    Main function that reads a file and handles errors.
    """
    
    # Define the filename to read
    filename = "sample.txt"
    
    try:
        # Try to open and read the file
        with open(filename, "r") as file:
            # Print header message
            print("Reading file content:")
            
            # Read and print each line with line numbers
            line_number = 1
            for line in file:
                # Remove the newline character at the end of each line
                print(f"Line {line_number}: {line.strip()}")
                line_number += 1
    
    except FileNotFoundError:
        # Handle the error if file does not exist
        print(f"Error: The file '{filename}' was not found.")


# Run the program
if __name__ == "__main__":
    main()
