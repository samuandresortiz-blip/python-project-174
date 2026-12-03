# gendiff

[![CI](https://github.com/samuandresortiz-blip/python-project-174/actions/workflows/ci.yml/badge.svg)](https://github.com/samuandresortiz-blip/python-project-174/actions/workflows/ci.yml)

Herramienta CLI y biblioteca en Python para comparar dos archivos de configuración JSON y mostrar sus diferencias.

## Instalación

```bash
uv sync
```

## Uso desde la terminal

```bash
uv run gendiff file1.json file2.json
uv run gendiff -f plain file1.json file2.json
uv run gendiff -f json file1.json file2.json
```

## Uso desde Python

```python
from gendiff import generate_diff

diff = generate_diff("file1.json", "file2.json")
print(diff)
```

## Demostración con asciinema

[![asciicast](https://asciinema.org/a/TU_ID_CAST.svg)](https://asciinema.org/a/TU_ID_CAST)

