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


def _render_nodes(nodes, depth):
    sign_indent = _make_indent(depth)[:-2]
    plain_indent = _make_indent(depth)
    lines = []
    for node in nodes:
        key = node["key"]
        node_type = node["type"]
        if node_type == "removed":
            val = _format_value(node["value"], depth)
            lines.append(f"{sign_indent}- {key}: {val}")
        elif node_type == "added":
            val = _format_value(node["value"], depth)
            lines.append(f"{sign_indent}+ {key}: {val}")
        elif node_type == "nested":
            nested = _render_nodes(node["children"], depth + 1)
            lines.append(f"{plain_indent}{key}: {{")
            lines.extend(nested)
            lines.append(f"{plain_indent}}}")
        elif node_type == "unchanged":
            val = _format_value(node["value"], depth)
            lines.append(f"{plain_indent}{key}: {val}")
        else:
            old_val = _format_value(node["old"], depth)
            new_val = _format_value(node["new"], depth)
            lines.append(f"{sign_indent}- {key}: {old_val}")
            lines.append(f"{sign_indent}+ {key}: {new_val}")
    return lines


def format_stylish(tree):
    return chr(10).join(["{"] + _render_nodes(tree, 1) + ["}"])
