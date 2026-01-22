# =============================================================================
# Program: File Writer and Appender
# Description: This program writes user input to a file, appends additional
#              data, and displays the final content.
# Module: Files, Exceptions, and Errors in Python
# =============================================================================

def main():
    """
    Main function that writes, appends, and reads a file.
    """
    
    # Define the filename
    filename = "output.txt"
    
    # Step 1: Get user input and write to file
    text_to_write = input("Enter text to write to the file: ")
    
    # Open file in write mode ('w') - creates new file or overwrites existing
    with open(filename, "w") as file:
        file.write(text_to_write + "\n")
    
    print(f"Data successfully written to {filename}.")
    
    # Step 2: Get additional input and append to file
    print()  # Empty line for formatting
    text_to_append = input("Enter additional text to append: ")
    
    # Open file in append mode ('a') - adds to end of file
    with open(filename, "a") as file:
        file.write(text_to_append + "\n")
    
    print("Data successfully appended.")
    
    # Step 3: Read and display the final content
    print()  # Empty line for formatting
    print(f"Final content of {filename}:")
    
    with open(filename, "r") as file:
        for line in file:
            print(line.strip())


# Run the program
if __name__ == "__main__":
    main()
