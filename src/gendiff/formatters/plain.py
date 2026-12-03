def _format_value(value):
    if isinstance(value, dict):
        return "[complex value]"
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, str):
        return f"'{value}'"
    return str(value)


def _render_lines(tree, parent_path=""):
    lines = []
    for node in tree:
        key = node["key"]
        prop_path = f"{parent_path}.{key}" if parent_path else key
        node_type = node["type"]
        if node_type == "added":
            val = _format_value(node["value"])
            lines.append(
                f"Property '{prop_path}' was added with value: {val}"
            )
        elif node_type == "removed":
            lines.append(f"Property '{prop_path}' was removed")
        elif node_type == "changed":
            old_val = _format_value(node["old"])
            new_val = _format_value(node["new"])
            lines.append(
                f"Property '{prop_path}' was updated. "
                f"From {old_val} to {new_val}"
            )
        elif node_type == "nested":
            lines.extend(_render_lines(node["children"], prop_path))
    return lines


def format_plain(tree):
    return chr(10).join(_render_lines(tree))
