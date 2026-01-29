# Makefile for macOS project setup

.PHONY: setup clean help

# Default target
all: setup

# Setup project dependencies
setup:
	@echo "Setting up project dependencies..."

	# Check if uv is available for faster, modern dependency management
	@if command -v uv >/dev/null 2>&1; then \
		echo "uv found, syncing project dependencies..."; \
		uv sync || echo "Failed to sync project dependencies"; \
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

# Clean installed dependencies (if applicable)
clean:
	@echo "Cleaning project dependencies..."

	# Check if uv is available for cleanup
	@if command -v uv >/dev/null 2>&1; then \
		echo "uv found, removing virtual environment..."; \
		rm -rf .venv || echo "No virtual environment to remove"; \
	else \
		echo "uv not found, falling back to pip cleanup..."; \
		if command -v python3 >/dev/null 2>&1; then \
			echo "Removing pip dependencies..."; \
			pip3 uninstall my-project -y || echo "No pip dependencies to remove"; \
		else \
			echo "Python not found, skipping pip cleanup"; \
		fi; \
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
		uv run python3 main.py || echo "Failed to run with uv"; \
	else \
		if command -v python3 >/dev/null 2>&1; then \
			python3 main.py || echo "Failed to run with python3"; \
		else \
			echo "Python not found. Please install Python first."; \
			exit 1; \
		fi; \
	fi

# Ensure that the run target is also included in the .PHONY list
.PHONY: setup-brew run