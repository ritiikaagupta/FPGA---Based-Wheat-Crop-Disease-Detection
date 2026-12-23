
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATASET_DIR = (
    BASE_DIR / "datasets" / "not_wheat"
    / "non_wheat" / "processed"
)

WHEAT_CLASSES = {
    "Wheat___Brown_Rust",
    "Wheat___healthy",
    "Wheat___Yellow_Rust",
}

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def count_images(folder):
    return sum(
        1 for file in folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in IMAGE_EXTENSIONS
    )


print("\n========== BINARY DATASET SUMMARY ==========")

for split in ["train", "val", "test"]:

    split_path = DATASET_DIR / split

    wheat_count = 0
    non_wheat_count = 0
    invalid_count = 0

    for category in split_path.iterdir():

        if not category.is_dir():
            continue

        count = sum(
            1 for file in category.rglob("*")
            if file.is_file()
            and file.suffix.lower() in IMAGE_EXTENSIONS
        )

        if category.name == "Invalid":
            invalid_count += count

        elif category.name in WHEAT_CLASSES:
            wheat_count += count

        else:
            non_wheat_count += count

    print(f"\n{split.upper()}")
    print("Wheat:", wheat_count)
    print("Non-wheat:", non_wheat_count)
    print("Invalid (excluded):", invalid_count)
    print("Total:", wheat_count + non_wheat_count + invalid_count)

print("\n========== CHECK COMPLETE ==========")
