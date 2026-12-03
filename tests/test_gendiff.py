from pathlib import Path
from gendiff import generate_diff


FIXTURES_DIR = Path(__file__).parent / "fixtures"


def test_generate_diff_flat_json():
    file1 = FIXTURES_DIR / "file1.json"
    file2 = FIXTURES_DIR / "file2.json"
    expected = (FIXTURES_DIR / "expected_flat.txt").read_text(encoding="utf-8")
    assert generate_diff(file1, file2) == expected
