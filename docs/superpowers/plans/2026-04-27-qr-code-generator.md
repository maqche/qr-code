# QR Code Generator Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Python CLI script that prompts for a string, image size, and filename, then generates a QR code PNG saved to an `output/` subfolder.

**Architecture:** A single `generate_qr.py` script with logic extracted into pure functions so they can be unit-tested independently from the CLI prompts. The `main()` function handles I/O; helper functions handle validation and generation.

**Tech Stack:** Python 3, `qrcode`, `Pillow`, `pytest`

---

## File Structure

| File | Purpose |
|---|---|
| `generate_qr.py` | Main script — CLI prompts, validation, QR generation, file saving |
| `requirements.txt` | Production dependencies (`qrcode`, `Pillow`) |
| `requirements-dev.txt` | Dev dependencies (`pytest`) |
| `tests/test_generate_qr.py` | Unit tests for validation and generation logic |

---

### Task 1: Project scaffolding

**Files:**
- Create: `requirements.txt`
- Create: `requirements-dev.txt`

- [ ] **Step 1: Create `requirements.txt`**

```
qrcode[pil]==8.0
Pillow==11.2.1
```

- [ ] **Step 2: Create `requirements-dev.txt`**

```
pytest==8.3.5
```

- [ ] **Step 3: Install dependencies**

Run:
```bash
pip install -r requirements.txt -r requirements-dev.txt
```
Expected: all packages install without errors.

- [ ] **Step 4: Commit**

```bash
git init
git add requirements.txt requirements-dev.txt
git commit -m "chore: add project dependencies"
```

---

### Task 2: Input validation functions

**Files:**
- Create: `generate_qr.py` (initial skeleton + validation functions)
- Create: `tests/test_generate_qr.py`

- [ ] **Step 1: Write failing tests for `parse_size`**

Create `tests/test_generate_qr.py`:

```python
import pytest
from generate_qr import parse_size, validate_filename


def test_parse_size_valid():
    assert parse_size("300") == 300


def test_parse_size_large():
    assert parse_size("1024") == 1024


def test_parse_size_not_an_integer():
    with pytest.raises(ValueError, match="positive integer"):
        parse_size("abc")


def test_parse_size_float_string():
    with pytest.raises(ValueError, match="positive integer"):
        parse_size("3.5")


def test_parse_size_zero():
    with pytest.raises(ValueError, match="positive integer"):
        parse_size("0")


def test_parse_size_negative():
    with pytest.raises(ValueError, match="positive integer"):
        parse_size("-10")


def test_validate_filename_valid():
    assert validate_filename("my_qr") == "my_qr"


def test_validate_filename_empty():
    with pytest.raises(ValueError, match="empty"):
        validate_filename("")


def test_validate_filename_whitespace_only():
    with pytest.raises(ValueError, match="empty"):
        validate_filename("   ")
```

- [ ] **Step 2: Run tests to verify they fail**

Run:
```bash
pytest tests/test_generate_qr.py -v
```
Expected: `ModuleNotFoundError: No module named 'generate_qr'`

- [ ] **Step 3: Implement `parse_size` and `validate_filename` in `generate_qr.py`**

Create `generate_qr.py`:

```python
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
    return value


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
```

- [ ] **Step 4: Run validation tests to verify they pass**

Run:
```bash
pytest tests/test_generate_qr.py -v
```
Expected: all 9 tests PASS.

- [ ] **Step 5: Commit**

```bash
git add generate_qr.py tests/test_generate_qr.py
git commit -m "feat: add validation functions with tests"
```

---

### Task 3: QR generation function tests

**Files:**
- Modify: `tests/test_generate_qr.py`

- [ ] **Step 1: Add failing tests for `generate_qr`**

Append to `tests/test_generate_qr.py`:

```python
import os
import tempfile
from PIL import Image
from generate_qr import generate_qr


def test_generate_qr_creates_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "test_qr.png")
        generate_qr("https://example.com", 300, output_path)
        assert os.path.isfile(output_path)


def test_generate_qr_correct_dimensions():
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "test_qr.png")
        generate_qr("hello", 400, output_path)
        img = Image.open(output_path)
        assert img.size == (400, 400)


def test_generate_qr_creates_output_subdir():
    with tempfile.TemporaryDirectory() as tmpdir:
        subdir = os.path.join(tmpdir, "output")
        output_path = os.path.join(subdir, "test_qr.png")
        generate_qr("test", 200, output_path)
        assert os.path.isfile(output_path)


def test_generate_qr_small_size():
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = os.path.join(tmpdir, "tiny.png")
        generate_qr("x", 50, output_path)
        img = Image.open(output_path)
        assert img.size == (50, 50)
```

- [ ] **Step 2: Run tests to verify new ones fail**

Run:
```bash
pytest tests/test_generate_qr.py -v
```
Expected: the 4 new `generate_qr` tests FAIL (function exists but may have issues — confirm failures are related to logic, not import errors).

- [ ] **Step 3: Run all tests to verify they all pass**

The `generate_qr` function was already written in Task 2. Run:
```bash
pytest tests/test_generate_qr.py -v
```
Expected: all 13 tests PASS. If any fail, fix `generate_qr` in `generate_qr.py` before continuing.

- [ ] **Step 4: Commit**

```bash
git add tests/test_generate_qr.py
git commit -m "test: add generate_qr integration tests"
```

---

### Task 4: Manual smoke test

**Files:** none (manual verification only)

- [ ] **Step 1: Run the script**

Run:
```bash
python generate_qr.py
```
At the prompts enter:
- String: `https://example.com`
- Size: `300`
- Filename: `smoke_test`

Expected output:
```
Saved to output/smoke_test.png
```

- [ ] **Step 2: Verify the file exists and has correct dimensions**

Run:
```bash
python -c "from PIL import Image; img = Image.open('output/smoke_test.png'); print(img.size)"
```
Expected: `(300, 300)`

- [ ] **Step 3: Verify error handling — bad size**

Run:
```bash
python generate_qr.py
```
At the prompts enter:
- String: `test`
- Size: `abc`

Expected output:
```
Error: size must be a positive integer.
```
Script exits cleanly.

- [ ] **Step 4: Verify error handling — empty filename**

Run:
```bash
python generate_qr.py
```
At the prompts enter:
- String: `test`
- Size: `200`
- Filename: *(press Enter with no input)*

Expected output:
```
Error: filename must not be empty.
```
Script exits cleanly.

- [ ] **Step 5: Commit smoke test output cleanup and final state**

```bash
git add output/.gitkeep 2>/dev/null || true
echo "*.png" >> output/.gitignore
git add output/.gitignore
git commit -m "chore: ignore generated PNGs in output folder"
```

---

## Self-Review Checklist

- [x] **Spec coverage:** auto-detect QR version (`version=None, fit=True`) ✓, error correction M ✓, prompts for string/size/filename ✓, output in `output/` ✓, directory created if absent (`os.makedirs`) ✓, size = total pixels (`resize`) ✓
- [x] **Placeholders:** none
- [x] **Type consistency:** `parse_size` returns `int`, `validate_filename` returns `str`, `generate_qr` takes `(str, int, str)` — consistent across all tasks ✓
