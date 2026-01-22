# Assignment 4: Module 5 - Files, Exceptions, and Errors in Python

[![Python Version](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)

## 📚 Overview

This repository contains Python programs demonstrating **file handling** and **exception handling** in Python. These examples show how to read, write, and append to files while handling errors gracefully.

---

## 📋 Assignment Tasks

### Task 1: Read a File and Handle Errors
**File:** `file_reader.py`

**Problem Statement:**
1. Opens and reads a text file named `sample.txt`
2. Prints its content line by line
3. Handles errors gracefully if the file does not exist

### Task 2: Write and Append Data to a File
**File:** `file_writer.py`

**Problem Statement:**
1. Takes user input and writes it to a file named `output.txt`
2. Appends additional data to the same file
3. Reads and displays the final content of the file

---

## 🎯 Learning Objectives

After completing these exercises, you will understand:

- ✅ How to open and read files in Python
- ✅ How to write and append data to files
- ✅ How to use `try-except` blocks for error handling
- ✅ How to handle `FileNotFoundError` exceptions
- ✅ How to use the `with` statement for file operations

---

## 📁 Project Structure

```
python-files-exceptions-assignment4/
│
├── file_reader.py     # Task 1: Read file with error handling
├── file_writer.py     # Task 2: Write and append to file
├── sample.txt         # Sample text file for Task 1
└── README.md          # This documentation file
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your computer
- A terminal or command prompt
- A text editor or IDE (VS Code recommended)

### Running the Programs

#### Task 1: File Reader

```bash
python file_reader.py
```

**If the file exists:**
```
Reading file content:
Line 1: This is a sample text file.
Line 2: It contains multiple lines.
```

**If the file does not exist:**
```
Error: The file 'sample.txt' was not found.
```

#### Task 2: File Writer

```bash
python file_writer.py
```

**Sample Output:**
```
Enter text to write to the file: Hello, Python!
Data successfully written to output.txt.

Enter additional text to append: Learning file handling in Python.
Data successfully appended.

Final content of output.txt:
Hello, Python!
Learning file handling in Python.
```

---

## 📖 Concepts Explained

### 1. Opening Files

Python uses the `open()` function with different modes:

| Mode | Description |
|------|-------------|
| `'r'` | Read mode (default) |
| `'w'` | Write mode (creates new or overwrites) |
| `'a'` | Append mode (adds to end of file) |

### 2. The `with` Statement

The `with` statement automatically closes the file after operations:

```python
with open("filename.txt", "r") as file:
    content = file.read()
# File is automatically closed here
```

### 3. Exception Handling

```python
try:
    # Code that might cause an error
    file = open("sample.txt", "r")
except FileNotFoundError:
    # Handle the error gracefully
    print("Error: File not found.")
```

### 4. Reading Files Line by Line

```python
with open("file.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes newline characters
```

---

## ✅ Features

- Clean, beginner-friendly code with meaningful comments
- Proper error handling using try-except blocks
- Clear output formatting matching expected results
- Uses `with` statement for safe file handling

---

## 📝 Reference

Python Course - Module 5: Files, Exceptions, and Errors in Python

---

## 👤 Author

**Student Assignment**  
Module 5: Files, Exceptions, and Errors in Python

---

*Happy Coding! 🐍*
