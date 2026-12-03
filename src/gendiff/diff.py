import json


def _format_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    return str(value)


def generate_diff(first_file, second_file):
    with open(first_file, encoding="utf-8") as f1:
        data1 = json.load(f1)
    with open(second_file, encoding="utf-8") as f2:
        data2 = json.load(f2)

    keys = sorted(set(data1.keys()) | set(data2.keys()))
    lines = ["{"]

    for key in keys:
        in_first = key in data1
        in_second = key in data2
        val1 = data1.get(key)
        val2 = data2.get(key)

        if in_first and not in_second:
            lines.append(f"  - {key}: {_format_value(val1)}")
        elif in_second and not in_first:
            lines.append(f"  + {key}: {_format_value(val2)}")
        elif val1 == val2:
            lines.append(f"    {key}: {_format_value(val1)}")
        else:
            lines.append(f"  - {key}: {_format_value(val1)}")
            lines.append(f"  + {key}: {_format_value(val2)}")

    lines.append("}")
    return chr(10).join(lines)
