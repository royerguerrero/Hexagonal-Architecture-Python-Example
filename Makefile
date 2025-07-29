.PHONY: help install install-dev run clean test

help: ## Show this help
	@egrep -h '\s##\s' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install production dependencies
	pip install -r requirements.txt

install-dev: ## Install development dependencies
	pip install -r dev-requirements.txt

run: ## Run the FastAPI development server
	fastapi dev src/api/main.py

clean: ## Remove Python cache files and build artifacts
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +

test: ## Run tests with pytest
	pytest

test-cov: ## Run tests with coverage report
	pytest --cov=src --cov-report=html --cov-report=term-missing

test-watch: ## Run tests in watch mode
	pytest-watch

test-fast: ## Run only fast tests (skip slow markers)
	pytest -m "not slow"

test-unit: ## Run only unit tests
	pytest tests/contexts/*/domain/ -v

test-integration: ## Run only integration tests
	pytest tests/contexts/*/application/ tests/contexts/*/infrastructure/ tests/api/routers/ tests/api/schemas/ -v

test-api: ## Run only API tests
	pytest tests/api/ -v

test-e2e: ## Run only end-to-end tests
	pytest tests/e2e/ -v

test-all: ## Run all tests with coverage
	pytest --cov=src --cov-report=html --cov-report=term-missing -v

