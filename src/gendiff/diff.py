import json
from pathlib import Path
from gendiff.parser import parse_content


INDENT_STEP = 4


def _make_indent(depth):
    return " " * (depth * INDENT_STEP)


def _format_stylish_scalar(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    return str(value)


def _format_stylish_value(value, depth):
    if not isinstance(value, dict):
        return _format_stylish_scalar(value)
    inner_indent = _make_indent(depth + 1)
    close_indent = _make_indent(depth)
    lines = ["{"]
    for key in sorted(value.keys()):
        formatted = _format_stylish_value(value[key], depth + 1)
        lines.append(f"{inner_indent}{key}: {formatted}")
    lines.append(f"{close_indent}}}")
    return chr(10).join(lines)


def _build_tree(data1, data2):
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
            tree.append({"key": key, "type": "nested", "children": _build_tree(val1, val2)})
        elif val1 == val2:
            tree.append({"key": key, "type": "unchanged", "value": val1})
        else:
            tree.append({"key": key, "type": "changed", "old": val1, "new": val2})
    return tree


def _render_stylish_nodes(nodes, depth):
    sign_indent = _make_indent(depth)[:-2]
    plain_indent = _make_indent(depth)
    lines = []
    for node in nodes:
        key = node["key"]
        node_type = node["type"]
        if node_type == "removed":
            val = _format_stylish_value(node["value"], depth)
            lines.append(f"{sign_indent}- {key}: {val}")
        elif node_type == "added":
            val = _format_stylish_value(node["value"], depth)
            lines.append(f"{sign_indent}+ {key}: {val}")
        elif node_type == "nested":
            nested = _render_stylish_nodes(node["children"], depth + 1)
            lines.append(f"{plain_indent}{key}: {{")
            lines.extend(nested)
            lines.append(f"{plain_indent}}}")
        elif node_type == "unchanged":
            val = _format_stylish_value(node["value"], depth)
            lines.append(f"{plain_indent}{key}: {val}")
        else:
            old_val = _format_stylish_value(node["old"], depth)
            new_val = _format_stylish_value(node["new"], depth)
            lines.append(f"{sign_indent}- {key}: {old_val}")
            lines.append(f"{sign_indent}+ {key}: {new_val}")
    return lines


def _format_stylish(tree):
    return chr(10).join(["{"] + _render_stylish_nodes(tree, 1) + ["}"])


def _format_plain_value(value):
    if isinstance(value, dict):
        return "[complex value]"
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, str):
        return f"'{value}'"
    return str(value)


def _format_plain(tree, parent_path=""): 
    lines = []
    for node in tree:
        prop_path = f"{parent_path}.{node['key']}" if parent_path else node["key"]
        node_type = node["type"]
        if node_type == "added":
            val = _format_plain_value(node["value"])
            lines.append(f"Property '{prop_path}' was added with value: {val}")
        elif node_type == "removed":
            lines.append(f"Property '{prop_path}' was removed")
        elif node_type == "changed":
            old_val = _format_plain_value(node["old"])
            new_val = _format_plain_value(node["new"])
            lines.append(f"Property '{prop_path}' was updated. From {old_val} to {new_val}")
        elif node_type == "nested":
            lines.extend(_format_plain(node["children"], prop_path))
    return chr(10).join(lines)


def generate_diff(first_file, second_file, format_name="stylish"):
    path1 = Path(first_file)
    path2 = Path(second_file)
    data1 = parse_content(path1.read_text(encoding="utf-8"), path1.suffix)
    data2 = parse_content(path2.read_text(encoding="utf-8"), path2.suffix)
    tree = _build_tree(data1, data2)
    if format_name == "stylish":
        return _format_stylish(tree)
    if format_name == "plain":
        return _format_plain(tree)
    raise ValueError(f"Unsupported format: {format_name}")
