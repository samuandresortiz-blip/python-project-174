from pathlib import Path
from gendiff import generate_diff


FIXTURES_DIR = Path(__file__).parent / "fixtures"


def test_generate_diff_flat_json():
    file1 = FIXTURES_DIR / "file1.json"
    file2 = FIXTURES_DIR / "file2.json"
    expected = (FIXTURES_DIR / "expected_flat.txt").read_text(encoding="utf-8")
    assert generate_diff(file1, file2) == expected


def test_generate_diff_nested_json():
    file1 = Path(__file__).parent / "test_data" / "nested1.json"
    file2 = Path(__file__).parent / "test_data" / "nested2.json"
    expected = (Path(__file__).parent / "test_data" / "expected_nested.txt").read_text(encoding="utf-8")
    assert generate_diff(file1, file2) == expected


def test_generate_diff_plain_format():
    file1 = Path(__file__).parent / "test_data" / "nested1.json"
    file2 = Path(__file__).parent / "test_data" / "nested2.json"
    expected = (Path(__file__).parent / "test_data" / "expected_plain.txt").read_text(encoding="utf-8")
    assert generate_diff(file1, file2, "plain") == expected


def test_generate_diff_yaml_files():
    file1 = Path(__file__).parent / "test_data" / "file1.yml"
    file2 = Path(__file__).parent / "test_data" / "file2.yml"
    expected = (Path(__file__).parent / "fixtures" / "expected_flat.txt").read_text(encoding="utf-8")
    assert generate_diff(file1, file2) == expected
