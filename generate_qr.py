import os
import qrcode
from PIL import Image


def parse_size(value: str) -> int:
    try:
        size = int(value)
    except ValueError:
        raise ValueError("size must be a positive integer.")
    if size <= 0:
        raise ValueError("size must be a positive integer.")
    return size


def validate_filename(value: str) -> str:
    if not value.strip():
        raise ValueError("filename must not be empty.")
    if os.path.basename(value.strip()) != value.strip():
        raise ValueError("filename must not contain path separators.")
    return value.strip()


def generate_qr(text: str, size: int, output_path: str) -> None:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    img = img.resize((size, size), Image.NEAREST)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    img.save(output_path)


def main():
    text = input("Enter string to encode: ").strip()
    if not text:
        print("Error: string to encode must not be empty.")
        return

    raw_size = input("Enter output size in pixels (e.g. 300): ").strip()
    try:
        size = parse_size(raw_size)
    except ValueError as e:
        print(f"Error: {e}")
        return

    filename = input("Enter output filename (without extension): ").strip()
    try:
        filename = validate_filename(filename)
    except ValueError as e:
        print(f"Error: {e}")
        return

    output_path = os.path.join("output", f"{filename}.png")
    generate_qr(text, size, output_path)
    print(f"\nSaved to {output_path}")


if __name__ == "__main__":
    main()
