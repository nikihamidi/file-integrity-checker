
# File Integrity Checker 🔐

## Project Description
A Python-based application that calculates the SHA-256 hash of a file and helps verify its integrity.

## Features
- Calculates SHA-256 file hashes.
- Reads files in small chunks.
- Compares the calculated hash with an original hash.
- Detects possible file modifications.
- Handles invalid file paths.

## Technologies Used
- Python 3
- hashlib
- os

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python file_integrity.py
```

5. Enter the file path.
6. View the calculated SHA-256 hash.
7. Enter the original hash to compare, or press Enter to skip.

## Project Structure

```text
file-integrity-checker/
├── file_integrity.py
└── README.md
```

## Purpose
This project was developed to practice Python programming and learn about file integrity verification and cryptographic hashing.

## Author
Niki Hamidi

Computer Engineering Student
