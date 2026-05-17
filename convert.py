import os
import sys
from pathlib import Path
from PIL import Image
from slugify import slugify


def get_image_path():
    while True:
        path = input("Enter image path: ").strip().strip('"').strip("'")
        if os.path.isfile(path):
            return path
        print(f"File not found: {path}")


def get_resize_option(image):
    while True:
        choice = input(f"Original size: {image.width}x{image.height}. Resize? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            while True:
                try:
                    width = int(input("Enter new width: "))
                    if width > 0:
                        ratio = width / image.width
                        height = int(image.height * ratio)
                        return image.resize((width, height), Image.LANCZOS)
                    print("Width must be positive.")
                except ValueError:
                    print("Enter a valid number.")
        elif choice in ("n", "no"):
            return image
        print("Enter 'y' or 'n'.")


def get_format():
    formats = ["jpeg", "webp", "png", "bmp", "tiff", "gif"]
    while True:
        fmt = input(f"Output format ({'/'.join(formats)}): ").strip().lower()
        if fmt in formats:
            return fmt
        print(f"Choose from: {', '.join(formats)}")


def get_filename(image_path, output_format):
    original_name = Path(image_path).stem
    suggested = slugify(original_name)
    ext = "jpg" if output_format == "jpeg" else output_format
    while True:
        name = input(f"Output filename (default: {suggested}.{ext}): ").strip()
        if not name:
            name = suggested
        name = slugify(name) if name != suggested else name
        if not name:
            print("Filename cannot be empty.")
            continue
        return f"{name}.{ext}"


def main():
    print("=== Image Converter ===")
    image_path = get_image_path()

    image = Image.open(image_path).convert("RGBA")

    image = get_resize_option(image)

    output_format = get_format()

    output_name = get_filename(image_path, output_format)

    output_dir = os.path.dirname(os.path.abspath(image_path))
    output_path = os.path.join(output_dir, output_name)

    if output_format == "jpeg":
        image = image.convert("RGB")

    save_kwargs = {}
    if output_format == "jpeg":
        save_kwargs["quality"] = 95
    elif output_format == "webp":
        save_kwargs["quality"] = 90
    elif output_format == "png":
        save_kwargs["optimize"] = True

    image.save(output_path, output_format, **save_kwargs)

    file_size = os.path.getsize(output_path)
    size_kb = file_size / 1024
    print(f"\nSaved: {output_path}")
    print(f"Size: {size_kb:.2f} KB")
    print(f"Dimensions: {image.width}x{image.height}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCancelled.")
        sys.exit(0)
