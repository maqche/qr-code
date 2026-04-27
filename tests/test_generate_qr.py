import os
import tempfile

import pytest
from PIL import Image

from generate_qr import parse_size, validate_filename, generate_qr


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


def test_validate_filename_path_traversal():
    with pytest.raises(ValueError, match="path separators"):
        validate_filename("../evil")


def test_validate_filename_absolute_path():
    with pytest.raises(ValueError, match="path separators"):
        validate_filename("/etc/passwd")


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
