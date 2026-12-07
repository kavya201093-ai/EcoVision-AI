
from pathlib import Path

# Find the main project directory
project_dir = Path(__file__).resolve().parent.parent

# Dataset location
dataset_dir = project_dir / "dataset"

# Six waste categories
categories = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

# Supported image formats
image_formats = {".jpg", ".jpeg", ".png"}

print("=" * 45)
print("          ECOVISION AI DATASET CHECK")
print("=" * 45)

if not dataset_dir.exists():
    print("ERROR: Dataset folder not found!")
else:
    total_images = 0

    for category in categories:

        # Locate the category folder, even if nested
        folders = [
            folder for folder in dataset_dir.rglob("*")
            if folder.is_dir() and folder.name.lower() == category
        ]

        if not folders:
            print(f"{category.capitalize():12}: NOT FOUND")
            continue

        folder = folders[0]

        # Count images
        images = [
            file for file in folder.rglob("*")
            if file.is_file() and file.suffix.lower() in image_formats
        ]

        count = len(images)
        total_images += count

        print(f"{category.capitalize():12}: {count} images")

    print("-" * 45)
    print(f"TOTAL IMAGES: {total_images}")
    print("=" * 45)
