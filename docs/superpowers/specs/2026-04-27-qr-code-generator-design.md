# QR Code Generator — Design Spec

**Date:** 2026-04-27

## Overview

A single-file Python CLI script that prompts the user for a string to encode, an output image size, and an output filename, then generates a QR code PNG saved to an `output/` subfolder.

## Dependencies

- `qrcode` — QR code generation
- `Pillow` — image rendering and resizing

Managed via `requirements.txt`.

## Architecture

Single script: `generate_qr.py`. No sub-modules. All logic is contained in one file.

## User Flow

```
$ python generate_qr.py
Enter string to encode: https://example.com
Enter output size in pixels (e.g. 300): 400
Enter output filename (without extension): my_qr

Saved to output/my_qr.png
```

## Implementation Details

1. Prompt for three inputs via `input()`:
   - String to encode (any non-empty string)
   - Output size in pixels (positive integer)
   - Output filename without extension (non-empty string)

2. Validate inputs:
   - Size must be a positive integer — exit with a clear error message if not
   - Filename must be non-empty — exit with a clear error message if not

3. Generate QR code using the `qrcode` library:
   - `version=None` — auto-detect minimum version to fit the input
   - `error_correction=qrcode.constants.ERROR_CORRECT_M` — 15% recovery (standard default)

4. Render to a PIL image via `qrcode`'s built-in PIL factory.

5. Resize the image to `size × size` pixels using `Image.NEAREST` resampling to preserve crisp, sharp pixel edges.

6. Ensure `output/` directory exists using `os.makedirs("output", exist_ok=True)`.

7. Save the final image as `output/<filename>.png`.

## Error Handling

| Condition | Behavior |
|---|---|
| Size is not an integer | Exit with message: `"Error: size must be a positive integer."` |
| Size is zero or negative | Exit with message: `"Error: size must be a positive integer."` |
| Filename is empty | Exit with message: `"Error: filename must not be empty."` |
| Output file already exists | Overwrite silently |

## File Structure

```
qr-code/
├── generate_qr.py
├── requirements.txt
└── output/          # created at runtime if absent
```
