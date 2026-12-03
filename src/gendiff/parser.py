import json
import yaml


def parse_content(content, fmt):
    normalized = fmt.lower().lstrip(".")
    if normalized == "json":
        return json.loads(content) or {}
    if normalized in ("yml", "yaml"):
        return yaml.safe_load(content) or {}
    raise ValueError(f"Unsupported file format: {fmt}")
