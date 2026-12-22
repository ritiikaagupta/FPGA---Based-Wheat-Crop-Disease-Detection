
from pathlib import Path

# Dataset locations
BASE_DIR = Path(__file__).resolve().parent

WHEAT_DIR = BASE_DIR / "datasets" / "wheat_leaf" / "Original Dataset"

NON_WHEAT_DIR = (
    BASE_DIR / "datasets" / "not_wheat" / "non_wheat" / "processed"
)

def count_images(folder):
    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

    return sum(
        1 for file in folder.rglob("*")
        if file.is_file() and file.suffix.lower() in extensions
    )

print("\n========== DATASET CHECK ==========\n")

for name, path in [
    ("Wheat Dataset", WHEAT_DIR),
    ("Non-Wheat Dataset", NON_WHEAT_DIR),
]:
    print(f"\n{name}")
    print("-" * 35)

    if not path.exists():
        print("ERROR: Folder not found!")
        print("Expected path:", path)
        continue

    print("Folder found!")

    if name == "Wheat Dataset":
        for category in sorted(path.iterdir()):
            if category.is_dir():
                print(f"{category.name}: {count_images(category)} images")

    else:
        for split in ["train", "val", "test"]:
            split_path = path / split

            if split_path.exists():
                print(f"{split}: {count_images(split_path)} images")
            else:
                print(f"{split}: NOT FOUND")

print("\n========== CHECK COMPLETE ==========\n")

