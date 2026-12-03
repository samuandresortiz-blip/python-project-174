import json


INDENT_STEP = 4


def _make_indent(depth):
    return " " * (depth * INDENT_STEP)


def _format_scalar(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    return str(value)


def _format_value(value, depth):
    if not isinstance(value, dict):
        return _format_scalar(value)
    inner_indent = _make_indent(depth + 1)
    close_indent = _make_indent(depth)
    lines = ["{"]
    for key in sorted(value.keys()):
        formatted = _format_value(value[key], depth + 1)
        lines.append(f"{inner_indent}{key}: {formatted}")
    lines.append(f"{close_indent}}}")
    return chr(10).join(lines)


def _build_diff_lines(data1, data2, depth=1):
    sign_indent = _make_indent(depth)[:-2]
    plain_indent = _make_indent(depth)
    keys = sorted(set(data1.keys()) | set(data2.keys()))
    lines = []
    for key in keys:
        in_first = key in data1
        in_second = key in data2
        val1 = data1.get(key)
        val2 = data2.get(key)
        if in_first and not in_second:
            lines.append(f"{sign_indent}- {key}: {_format_value(val1, depth)}")
        elif in_second and not in_first:
            lines.append(f"{sign_indent}+ {key}: {_format_value(val2, depth)}")
        elif isinstance(val1, dict) and isinstance(val2, dict):
            nested = _build_diff_lines(val1, val2, depth + 1)
            lines.append(f"{plain_indent}{key}: {{")
            lines.extend(nested)
            lines.append(f"{plain_indent}}}")
        elif val1 == val2:
            lines.append(f"{plain_indent}{key}: {_format_value(val1, depth)}")
        else:
            lines.append(f"{sign_indent}- {key}: {_format_value(val1, depth)}")
            lines.append(f"{sign_indent}+ {key}: {_format_value(val2, depth)}")
    return lines


def generate_diff(first_file, second_file, format_name="stylish"):
    with open(first_file, encoding="utf-8") as f1:
        data1 = json.load(f1)
    with open(second_file, encoding="utf-8") as f2:
        data2 = json.load(f2)
    if format_name != "stylish":
        raise ValueError(f"Unsupported format: {format_name}")
    lines = ["{"] + _build_diff_lines(data1, data2, depth=1) + ["}"]
    return chr(10).join(lines)
