# Makefile for macOS project setup

.PHONY: setup clean help test lint format

# Default target
all: setup

# Setup project dependencies
setup:
	@echo "Setting up project dependencies..."

	# Check if uv is available for faster, modern dependency management
	@if command -v uv >/dev/null 2>&1; then \
		echo "uv found, syncing project dependencies..."; \
		uv sync --all-extras || echo "Failed to sync project dependencies"; \
	else \
		echo "uv not found, falling back to pip..."; \
		if command -v python3 >/dev/null 2>&1; then \
			echo "Python found, installing project using pip..."; \
			pip3 install -e . || echo "Failed to install pip dependencies"; \
		else \
			echo "Python not found. Please install Python first."; \
			exit 1; \
		fi; \
	fi

# Run tests
test:
	@echo "Running tests..."
	@if command -v uv >/dev/null 2>&1; then \
		uv run pytest || echo "Tests failed"; \
	else \
		if command -v python3 >/dev/null 2>&1; then \
			python3 -m pytest || echo "Tests failed"; \
		else \
			echo "Python not found. Cannot run tests."; \
			exit 1; \
		fi; \
	fi

# Lint code
lint:
	@echo "Running linters..."
	@if command -v uv >/dev/null 2>&1; then \
		echo "Running black..."; \
		uv run black --check pdf2text || exit 1; \
		echo "Running flake8..."; \
		uv run flake8 pdf2text || exit 1; \
		echo "Running pylint..."; \
		uv run pylint pdf2text || exit 1; \
	else \
		echo "Running black..."; \
		python3 -m black --check pdf2text || exit 1; \
		echo "Running flake8..."; \
		python3 -m flake8 pdf2text || exit 1; \
		echo "Running pylint..."; \
		python3 -m pylint pdf2text || exit 1; \
	fi

# Format code
format:
	@echo "Formatting code..."
	@if command -v uv >/dev/null 2>&1; then \
		uv run black pdf2text || exit 1; \
	else \
		python3 -m black pdf2text || exit 1; \
	fi

# Help target
help:
	@echo "Available targets:"
	@echo "  setup   - Install all project dependencies (using uv or pip)"
	@echo "  clean   - Remove installed dependencies (using uv or pip)"
	@echo "  help    - Show this help message"

# Show help if no target is specified
.DEFAULT_GOAL := help

# Additional checks for Homebrew (if desired)
setup-brew:
	@if command -v brew >/dev/null 2>&1; then \
		echo "Homebrew found, installing dependencies..."; \
		brew bundle --file=./Brewfile || echo "No Brewfile found, skipping Homebrew installation."; \
	else \
		echo "Homebrew not found. Please install Homebrew first: https://brew.sh"; \
	fi

# Target to run the application (if needed)
run:
	@echo "Running the application..."
	@if command -v uv >/dev/null 2>&1; then \
		uv run python3 -m pdf2text || echo "Failed to run with uv"; \
	else \
		if command -v python3 >/dev/null 2>&1; then \
			python3 -m pdf2text || echo "Failed to run with python3"; \
		else \
			echo "Python not found. Please install Python first."; \
			exit 1; \
		fi; \
	fi

# Ensure that the run target is also included in the .PHONY list
.PHONY: setup-brew run