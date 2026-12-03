from pathlib import Path
from gendiff.formatters import format_diff
from gendiff.parser import parse_content


def build_diff_tree(data1, data2):
    keys = sorted(set(data1.keys()) | set(data2.keys()))
    tree = []
    for key in keys:
        in_first = key in data1
        in_second = key in data2
        val1 = data1.get(key)
        val2 = data2.get(key)
        if in_first and not in_second:
            tree.append({"key": key, "type": "removed", "value": val1})
        elif in_second and not in_first:
            tree.append({"key": key, "type": "added", "value": val2})
        elif isinstance(val1, dict) and isinstance(val2, dict):
            children = build_diff_tree(val1, val2)
            tree.append({"key": key, "type": "nested", "children": children})
        elif val1 == val2:
            tree.append({"key": key, "type": "unchanged", "value": val1})
        else:
            node = {"key": key, "type": "changed", "old": val1, "new": val2}
            tree.append(node)
    return tree


def generate_diff(first_file, second_file, format_name="stylish"):
    path1 = Path(first_file)
    path2 = Path(second_file)
    data1 = parse_content(path1.read_text(encoding="utf-8"), path1.suffix)
    data2 = parse_content(path2.read_text(encoding="utf-8"), path2.suffix)
    tree = build_diff_tree(data1, data2)
    return format_diff(tree, format_name)
