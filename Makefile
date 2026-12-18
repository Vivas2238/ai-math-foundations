.PHONY: install lint test verify

PYTHON ?= .venv/bin/python
PIP ?= .venv/bin/pip
RUFF ?= .venv/bin/ruff
PYTEST ?= .venv/bin/pytest

install:
	$(PIP) install -e ".[dev]"

lint:
	$(RUFF) check .

test:
	$(PYTEST) -v

verify: lint test
