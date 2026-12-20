from pathlib import Path
from PIL import Image


def validate_assets(folder="assets"):
    folder = Path(folder)

    if not folder.exists():
        print("ERROR: Assets folder not found!")
        return False

    image_extensions = {".png", ".jpg", ".jpeg", ".webp"}
    image_files = [
        file for file in folder.rglob("*")
        if file.suffix.lower() in image_extensions
    ]

    if not image_files:
        print("ERROR: No images found!")
        return False

    valid_count = 0
    invalid_count = 0

    for image_path in image_files:
        try:
            with Image.open(image_path) as img:
                img.verify()

            with Image.open(image_path) as img:
                if img.width < 100 or img.height < 100:
                    raise ValueError("Image resolution too small")

            print(f"VALID: {image_path}")
            valid_count += 1

        except Exception as error:
            print(f"INVALID: {image_path} - {error}")
            invalid_count += 1

    print("\n--- ASSET REPORT ---")
    print(f"Valid images: {valid_count}")
    print(f"Invalid images: {invalid_count}")

    return invalid_count == 0


if __name__ == "__main__":
    validate_assets()
