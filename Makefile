VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
UVICORN := $(VENV)/bin/uvicorn

.DEFAULT_GOAL := help

.PHONY: help venv install run dev clean reset

help:
	@echo "Usage: make <target>"
	@echo ""
	@echo "Targets:"
	@echo "  venv     Create the virtual environment"
	@echo "  install  Install dependencies into the venv"
	@echo "  run      Run the app (production mode)"
	@echo "  dev      Run the app with --reload (development mode)"
	@echo "  clean    Remove __pycache__ and .pyc files"
	@echo "  reset    Remove the venv entirely"

$(VENV)/bin/activate:
	python3 -m venv $(VENV)

venv: $(VENV)/bin/activate
	@echo "Venv ready at $(VENV)/"

install: $(VENV)/bin/activate
	$(PIP) install --upgrade pip -q
	$(PIP) install -r requirements.txt
	@echo "Dependencies installed."

run: install
	$(UVICORN) main:app --host 0.0.0.0 --port 8000

dev: install
	$(UVICORN) main:app --host 0.0.0.0 --port 8000 --reload

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete

reset: clean
	rm -rf $(VENV)
	@echo "Venv removed."
