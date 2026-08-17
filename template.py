import os
from pathlib import Path

# Define your project directory structure here
list_of_files = [
    "src/_init_.py",
    "src/helper.py",
    "src/prompt.py",
    ".env",
    "setup.py",
    "app.py",
    "research/trials.ipynb"
]

def create_structure(files):
    for filepath in files:
        # Path ensures compatibility across Windows, Mac, and Linux
        path = Path(filepath)
        filedir, filename = os.path.split(path)

        # 1. Create the directory if it doesn't exist
        if filedir != "":
            os.makedirs(filedir, exist_ok=True)
            print(f"Created directory: {filedir}")

        # 2. Create the file if it doesn't exist or is empty
        if (not os.path.exists(path)) or (os.path.getsize(path) == 0):
            with open(path, "w") as f:
                pass  # Creates an empty file
            print(f"Created empty file: {filename}")
        else:
            print(f"Skipped (already exists): {filename}")

if __name__ == "__main__":
    create_structure(list_of_files)
    print("\nProject structure created successfully!")