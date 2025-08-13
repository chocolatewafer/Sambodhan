## Development Environment Setup

### Prerequisites
- Python 3.9+ (using 3.12 recommended)
- Git
- uv package and project manager (by Astral)

### Installation
1. Clone the repository
2. Install dependencies: `uv pip install -r pyproject.toml`
3. Set up pre-commit hooks: `pre-commit install`

You can then start with development.


## Git Workflow

### Commit Messages
Follow conventional commits:
- `feat: add new feature`
- `fix: resolve bug`
- `docs: update documentation`
- `style: formatting changes`
- `refactor: code restructuring`

### Branch Naming
- `feature/feature-name`
- `bugfix/issue-description`p
- `hotfix/urgent-fix`


## Pre-commit Hooks

We use pre-commit hooks to ensure code quality.
Active hooks include:
    -    trailing-whitespace
    -    end-of-file-fixer
    -    check-yaml
    -    check-added-large-files
    -    black
    -    isort
    -    flake8
    -    uv-lock


## Testing

### Running Tests
- Unit tests: `pytest tests/`
- Coverage: `pytest --cov=src`
- Minimum coverage: 80%

### Writing Tests
- Place tests in `tests/` directory
- Name test files `test_*.py`
- Use descriptive test function names (eg. test_login_with_correct_username_password.py)
