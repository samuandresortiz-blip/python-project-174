from pathlib import Path
from gendiff import generate_diff


BASE_DIR = Path(__file__).parent
FIXTURES_DIR = BASE_DIR / "fixtures"
TEST_DATA_DIR = BASE_DIR / "test_data"


def _read_text(path):
    return path.read_text(encoding="utf-8")


def test_generate_diff_flat_json():
    file1 = FIXTURES_DIR / "file1.json"
    file2 = FIXTURES_DIR / "file2.json"
    expected = _read_text(FIXTURES_DIR / "expected_flat.txt")
    assert generate_diff(file1, file2) == expected


def test_generate_diff_nested_json():
    file1 = TEST_DATA_DIR / "nested1.json"
    file2 = TEST_DATA_DIR / "nested2.json"
    expected = _read_text(TEST_DATA_DIR / "expected_nested.txt")
    assert generate_diff(file1, file2) == expected


def test_generate_diff_plain_format():
    file1 = TEST_DATA_DIR / "nested1.json"
    file2 = TEST_DATA_DIR / "nested2.json"
    expected = _read_text(TEST_DATA_DIR / "expected_plain.txt")
    assert generate_diff(file1, file2, "plain") == expected


def test_generate_diff_yaml_files():
    file1 = TEST_DATA_DIR / "file1.yml"
    file2 = TEST_DATA_DIR / "file2.yml"
    expected = _read_text(FIXTURES_DIR / "expected_flat.txt")
    assert generate_diff(file1, file2) == expected


def test_generate_diff_nested_yaml():
    file1 = TEST_DATA_DIR / "nested1.yml"
    file2 = TEST_DATA_DIR / "nested2.yml"
    expected = _read_text(TEST_DATA_DIR / "expected_nested.txt")
    assert generate_diff(file1, file2) == expected


def test_generate_diff_plain_yaml_format():
    file1 = TEST_DATA_DIR / "nested1.yml"
    file2 = TEST_DATA_DIR / "nested2.yml"
    expected = _read_text(TEST_DATA_DIR / "expected_plain.txt")
    assert generate_diff(file1, file2, "plain") == expected


def test_generate_diff_json_format():
    file1 = TEST_DATA_DIR / "nested1.json"
    file2 = TEST_DATA_DIR / "nested2.json"
    expected = _read_text(TEST_DATA_DIR / "expected_json.txt")
    assert generate_diff(file1, file2, "json") == expected


def test_generate_diff_json_yaml_format():
    file1 = TEST_DATA_DIR / "nested1.yml"
    file2 = TEST_DATA_DIR / "nested2.yml"
    expected = _read_text(TEST_DATA_DIR / "expected_json.txt")
    assert generate_diff(file1, file2, "json") == expected
