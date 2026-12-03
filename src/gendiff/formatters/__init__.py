from gendiff.formatters.json import format_json
from gendiff.formatters.plain import format_plain
from gendiff.formatters.stylish import format_stylish


def format_diff(tree, format_name="stylish"):
    if format_name == "stylish":
        return format_stylish(tree)
    if format_name == "plain":
        return format_plain(tree)
    if format_name == "json":
        return format_json(tree)
    raise ValueError(f"Unsupported format: {format_name}")
