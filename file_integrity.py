
import hashlib
import os

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                data = file.read(4096)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("Error: File not found.")
        return None


def main():
    file_path = input("Enter file path: ")

    if not os.path.isfile(file_path):
        print("Invalid file path.")
        return

    file_hash = calculate_hash(file_path)

    if file_hash:
        print("\nFile SHA-256 Hash:")
        print(file_hash)

        expected_hash = input(
            "\nEnter original hash (or press Enter to skip): "
        ).strip()

        if expected_hash:
            if file_hash.lower() == expected_hash.lower():
                print("\nFile integrity verified!")
            else:
                print("\nWarning: File may have been modified!")


if __name__ == "__main__":
    main()
