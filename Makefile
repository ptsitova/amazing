.PHONY: install run debug clean lint lint-strict

install:
	pip install -r requirements.txt

run:
	python3 a_maze_ing.py config.txt

debug:
	python3 -m pdb a_maze_ing.py config.txt

clean:
	find . -type d -name "__pycache__" -exec rm -r {} +
	find . -type d -name ".mypy_cache" -exec rm -r {} +
	find . -type d -name ".gitignore" -exec rm -r {} +

lint:
	flake8 .
	python3 -m mypy . \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs \
		--exclude '^(venv|\.venv|env|mlx)/'

lint-strict:
	flake8 .
	python3 -m mypy . \
		--strict \
		--exclude '^(venv|\.venv|env|mlx)/'
