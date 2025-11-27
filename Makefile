.PHONY: help install install-dev run migrate makemigrations test clean shell createsuperuser collectstatic

# Variables
PYTHON = python
VENV = venv
VENV_BIN = $(VENV)/Scripts
MANAGE = $(VENV_BIN)/python manage.py

# Default target
help:
	@echo "Available commands:"
	@echo "  make install          - Install dependencies"
	@echo "  make install-dev      - Install development dependencies"
	@echo "  make run              - Run Django development server"
	@echo "  make migrate          - Run database migrations"
	@echo "  make makemigrations   - Create new migration files"
	@echo "  make test             - Run tests"
	@echo "  make shell            - Open Django shell"
	@echo "  make createsuperuser  - Create Django superuser"
	@echo "  make collectstatic    - Collect static files"
	@echo "  make clean            - Clean Python cache files"
	@echo "  make venv             - Create virtual environment"

# Create virtual environment
venv:
	$(PYTHON) -m venv $(VENV)

# Install dependencies
install: venv
	$(VENV_BIN)/pip install --upgrade pip
	$(VENV_BIN)/pip install -r requirements.txt

# Install development dependencies (if you have a dev-requirements.txt)
install-dev: install
	@if [ -f dev-requirements.txt ]; then $(VENV_BIN)/pip install -r dev-requirements.txt; fi

# Run Django development server
run:
	$(MANAGE) runserver

# Run migrations
migrate:
	$(MANAGE) migrate

# Create migration files
makemigrations:
	$(MANAGE) makemigrations

# Run tests
test:
	$(MANAGE) test

# Open Django shell
shell:
	$(MANAGE) shell

# Create superuser
createsuperuser:
	$(MANAGE) createsuperuser

# Collect static files
collectstatic:
	$(MANAGE) collectstatic --noinput

# Clean Python cache files
clean:
	find . -type d -name "__pycache__" -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name "*.pyo" -delete 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -r {} + 2>/dev/null || true

# Setup project (install dependencies and run migrations)
setup: install migrate
	@echo "Setup complete!"

