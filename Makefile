install:
	uv sync

check:
	uv lock --check

lint:
	uv run flake8 src tests

test-coverage:
	uv run pytest --cov=gendiff --cov-report=term-missing

.PHONY: install check lint test-coverage
