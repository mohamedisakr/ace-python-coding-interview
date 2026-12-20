import os

# List of directory names you want to create
folders = [
    "Grade 1-2 Felix",
    "Grade 3-4 Ecolier",
    "Grade 5-6 Benjamin",
    "Grade 7-8 Kadett",
    "Grade 9-10 Junior",
    "Grade 11-12 Student"
]

# Loop through the list and create each folder
for folder in folders:
    try:
        os.makedirs(folder, exist_ok=True)
        print(f"Created: {folder}")
    except Exception as e:
        print(f"Error creating {folder}: {e}")
