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


def test_validate_filename_path_traversal():
    with pytest.raises(ValueError, match="path separators"):
        validate_filename("../evil")


def test_validate_filename_absolute_path():
    with pytest.raises(ValueError, match="path separators"):
        validate_filename("/etc/passwd")
