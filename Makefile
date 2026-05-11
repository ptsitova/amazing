.PHONY: install run debug clean lint lint-strict

PYTHON = python3
VENV = .venv
PIP = $(VENV)/bin/pip

venv:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install build mypy flake8

install:
	pip install -r requirements.txt

run:
	$(PYTHON) a_maze_ing.py config.txt

debug:
	$(PYTHON) -m pdb a_maze_ing.py config.txt

build:
	$(PYTHON) -m build
	cp ./dist/mazegen-1.0.0-py3-none-any.whl .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache
	rm -rf $(VENV)
	rm -rf dist
	rm -rf back_end/mazegen.egg-info

lint:
	$(PYTHON) -m flake8 back_end front_end
	$(PYTHON) -m mypy back_end front_end \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs \
