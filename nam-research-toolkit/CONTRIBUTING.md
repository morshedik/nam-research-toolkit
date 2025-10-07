# Contributing to NAM Research Toolkit

Thank you for your interest in contributing to the NAM Research Toolkit! This document provides guidelines and instructions for contributing.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [How to Contribute](#how-to-contribute)
- [Code Style](#code-style)
- [Testing](#testing)
- [Documentation](#documentation)
- [Pull Request Process](#pull-request-process)

## Code of Conduct

This project adheres to a Code of Conduct that all contributors are expected to follow. Please read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before contributing.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Set up the development environment
4. Create a new branch for your changes
5. Make your changes
6. Test your changes
7. Submit a pull request

## Development Setup

### Prerequisites
- Python 3.8 or higher
- Git
- A virtual environment tool (venv, conda, etc.)

### Setup Instructions

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/nam-research-toolkit.git
cd nam-research-toolkit

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with all dependencies
pip install -e ".[dev,docs]"

# Install pre-commit hooks
pre-commit install
```

### Verify Installation

```bash
# Run tests
pytest

# Check code style
black --check src/ tests/
flake8 src/ tests/
mypy src/nam_toolkit
```

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When creating a bug report, include:

- Clear, descriptive title
- Detailed steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)
- Error messages and stack traces
- Minimal code example if applicable

Use the bug report template when creating issues.

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- Clear, descriptive title
- Detailed description of the proposed functionality
- Use cases and examples
- Why this enhancement would be useful
- Possible implementation approach

Use the feature request template when creating issues.

### Contributing Code

1. **Find or create an issue** describing what you'll work on
2. **Comment on the issue** to let others know you're working on it
3. **Fork and create a branch** from `develop` (or `main` if no develop branch exists)
4. **Make your changes** following our code style guidelines
5. **Add or update tests** to cover your changes
6. **Update documentation** as needed
7. **Ensure all tests pass** and code passes linting
8. **Submit a pull request**

## Code Style

We follow these code style guidelines:

### Python Code Style
- **PEP 8** compliance
- **Black** for code formatting (line length: 100)
- **isort** for import sorting
- **Type hints** for function signatures
- **Docstrings** for all public modules, functions, classes, and methods (Google style)

### Example

```python
from typing import List, Optional

import pandas as pd
from nam_toolkit.utils import validate_email


def search_papers(
    query: str,
    years: str = "2020-2024",
    max_results: int = 200
) -> List[str]:
    """
    Search PubMed for papers matching the query.

    Args:
        query: PubMed search query string
        years: Year range in format "YYYY-YYYY"
        max_results: Maximum number of results to retrieve

    Returns:
        List of PubMed IDs

    Raises:
        ValueError: If year format is invalid

    Example:
        >>> pmids = search_papers("organoid", "2020-2024", 100)
        >>> len(pmids)
        100
    """
    # Implementation
    pass
```

### Documentation Style
- Use **Google-style docstrings**
- Include **type hints** in function signatures
- Provide **examples** in docstrings where helpful
- Keep line length to **100 characters**

### Commit Messages
Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
type(scope): subject

body

footer
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```
feat(search): add support for custom PubMed filters

fix(pdf): resolve timeout issues in PDF downloads

docs(readme): update installation instructions
```

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src/nam_toolkit --cov-report=html

# Run specific test file
pytest tests/test_search.py

# Run specific test
pytest tests/test_search.py::test_search_papers
```

### Writing Tests

- Place tests in the `tests/` directory
- Mirror the source structure (e.g., `src/nam_toolkit/core/search.py` → `tests/unit/test_search.py`)
- Use descriptive test names: `test_<function>_<scenario>_<expected_result>`
- Include unit tests, integration tests, and edge cases
- Aim for >80% code coverage

Example:
```python
import pytest
from nam_toolkit.core import PubMedSearchEngine


def test_search_papers_returns_pmids():
    """Test that search_papers returns a list of PMIDs."""
    engine = PubMedSearchEngine(email="test@example.com")
    pmids, metadata = engine.search_papers("cancer", max_results=10)

    assert isinstance(pmids, list)
    assert len(pmids) <= 10
    assert all(isinstance(pmid, str) for pmid in pmids)


def test_search_papers_invalid_year_format_raises_error():
    """Test that invalid year format raises ValueError."""
    engine = PubMedSearchEngine(email="test@example.com")

    with pytest.raises(ValueError):
        engine.search_papers("cancer", years="invalid")
```

## Documentation

### Building Documentation

```bash
cd docs
make html
```

Documentation will be generated in `docs/_build/html/`.

### Documentation Guidelines

- Update docstrings when modifying functions
- Add new modules to the API documentation
- Update user guides for new features
- Include code examples
- Keep documentation current with code changes

## Pull Request Process

1. **Update documentation** and tests
2. **Ensure CI passes** (all tests, linting, etc.)
3. **Update CHANGELOG.md** with your changes
4. **Request review** from maintainers
5. **Address feedback** promptly
6. **Squash commits** if requested
7. **Maintain a clean commit history**

### PR Requirements

- [ ] Code follows project style guidelines
- [ ] Tests added/updated and passing
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] No merge conflicts
- [ ] CI/CD checks passing
- [ ] Reviewed and approved

### Review Process

1. Automated checks run via GitHub Actions
2. Maintainers review code and provide feedback
3. Address feedback and push updates
4. Once approved, maintainers will merge

## Development Workflow

### Branching Strategy

- `main` - Stable releases
- `develop` - Development branch (if used)
- `feature/*` - New features
- `fix/*` - Bug fixes
- `docs/*` - Documentation updates

### Release Process

Releases are managed by maintainers:

1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md`
3. Create release tag
4. GitHub Actions automatically publishes to PyPI

## Questions?

- Check existing [GitHub Issues](https://github.com/yourusername/nam-research-toolkit/issues)
- Start a [Discussion](https://github.com/yourusername/nam-research-toolkit/discussions)
- Contact maintainers

## Recognition

Contributors are recognized in:
- GitHub contributors list
- Release notes
- Project documentation (for significant contributions)

Thank you for contributing to NAM Research Toolkit! 🎉
