# Contributing to Binlang

Thanks for your interest in contributing to Binlang! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Enhancements](#suggesting-enhancements)
- [Questions?](#questions)

---

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please read and adhere to our Code of Conduct:

- **Be Respectful**: Treat all community members with respect
- **Be Inclusive**: Welcome people of all backgrounds and skill levels
- **Be Collaborative**: Work together constructively
- **Be Professional**: Keep discussions focused and courteous

### Unacceptable Behavior

The following behaviors are not tolerated:
- Harassment or discrimination
- Offensive comments
- Threats
- Spam or commercial promotion

**Consequences**: Violations may result in warnings or removal from the project.

---

## How to Contribute

### Contribution Types

1. **🐛 Bug Reports**: Report issues you've found
2. **✨ Features**: Suggest new functionality
3. **📖 Documentation**: Improve guides and examples
4. **🧪 Tests**: Add test coverage
5. **🔍 Code Review**: Review and improve PRs
6. **💬 Feedback**: Share ideas and suggestions

### Contribution Levels

| Level | Time | Examples |
|-------|------|----------|
| **Easy** | 10-30 min | Documentation, typos, small tests |
| **Medium** | 1-2 hours | Feature addition, bug fix |
| **Hard** | 4+ hours | Major refactoring, complex features |

Start with "Easy" contributions to get familiar with the process!

---

## Getting Started

### Step 1: Fork the Repository

1. Go to [github.com/yourusername/binlang](https://github.com/yourusername/binlang)
2. Click "Fork" button (top-right)
3. Clone your fork:

```bash
git clone https://github.com/YOUR_USERNAME/binlang.git
cd binlang
```

### Step 2: Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies (for testing)
pip install pytest pytest-cov
```

### Step 3: Verify Setup

```bash
# Run tests to ensure everything works
python -m pytest tests/ -v
```

You should see all tests pass (26+ test cases).

---

## Development Workflow

### 1. Create a Branch

Create a descriptive branch name:

```bash
git checkout -b feature/add-hex-support
# or
git checkout -b fix/binary-validation-bug
```

**Branch Naming Convention:**
- `feature/` - New feature
- `fix/` - Bug fix
- `docs/` - Documentation
- `test/` - Test additions
- `refactor/` - Code refactoring

### 2. Make Changes

Edit `main.py` or `tests/test_converter.py` as needed.

**Example: Adding a new conversion function**

```python
def hex_to_binary(hex_string: str) -> str:
    """Convert hexadecimal to binary.

    Args:
        hex_string: Hexadecimal string (e.g., 'FF')

    Returns:
        Binary string (e.g., '11111111')

    Raises:
        ValueError: If input contains invalid hex characters
    """
    # Implementation
    pass
```

### 3. Add Tests

Always add tests for new functionality:

```python
def test_hex_to_binary_basic():
    """Test basic hex to binary conversion."""
    assert hex_to_binary("FF") == "11111111"
    assert hex_to_binary("00") == "00000000"
    assert hex_to_binary("AB") == "10101011"

def test_hex_to_binary_invalid():
    """Test hex validation."""
    with pytest.raises(ValueError):
        hex_to_binary("ZZ")  # Invalid hex
```

### 4. Run Tests Locally

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test
python -m pytest tests/test_converter.py::test_hex_to_binary_basic -v

# Run with coverage
python -m pytest tests/ --cov=. --cov-report=html
```

### 5. Commit Changes

Write clear commit messages:

```bash
git add .
git commit -m "Add hex to binary conversion support"
```

**Commit Message Format:**
```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types**: `feat`, `fix`, `docs`, `test`, `refactor`, `style`, `chore`

**Examples:**
```
feat(converter): add hex to binary support
fix(gui): correct binary validation error handling
docs(readme): update installation instructions
test(converter): add edge case tests for unicode
```

### 6. Push to Your Fork

```bash
git push origin feature/add-hex-support
```

---

## Coding Standards

### Code Style

Follow PEP 8 with these highlights:

```python
# ✓ Good
def ascii_to_binary(text: str) -> str:
    """Convert ASCII text to binary representation."""
    if not text:
        return ""

    result = []
    for char in text:
        # ...implementation
    return " ".join(result)

# ✗ Bad
def ascii_to_binary(text:str)->str:
    if not text:return ""
    result=[]
    for char in text:...
    return " ".join(result)
```

### Type Hints

Use type hints for all functions:

```python
# ✓ Good
def convert(text: str, target: str) -> str:
    pass

# ✗ Avoid
def convert(text, target):
    pass
```

### Docstrings

Write clear docstrings:

```python
def binary_to_ascii(binary_text: str) -> str:
    """Convert binary to ASCII text.

    Converts space-separated 8-bit binary bytes to ASCII text.
    Accepts flexible whitespace between bytes (spaces, tabs, newlines).

    Args:
        binary_text: Space-separated binary bytes (e.g., "01001000 01101001")

    Returns:
        ASCII text (e.g., "Hi")

    Raises:
        ValueError: If binary tokens aren't exactly 8 bits or contain non-0/1 chars

    Examples:
        >>> binary_to_ascii("01001000 01101001")
        'Hi'

        >>> binary_to_ascii("01001000\n01101001")  # Newline accepted
        'Hi'
    """
    # Implementation
    pass
```

### Comments

Keep comments meaningful:

```python
# ✓ Good: Explains WHY, not WHAT
# Validate binary length before processing to give clear error feedback
if len(token) != 8:
    raise ValueError(...)

# ✗ Avoid: Redundant comments
# Add token to list
binary_tokens.append(token)
```

### Line Length

Keep lines under 100 characters:

```python
# ✓ Good
error_msg = f"Binary token must be 8 bits, got {len(token)} bits at position {pos}"
result = binary_tokens  # Clear variable name, reasonable length

# ✗ Too long
error_message = f"Binary token must be exactly 8 bits long, but the token at position {loop_counter} has {len(binary_tokens[loop_counter])} bits instead"
```

---

## Testing

### Test Structure

Tests go in `tests/test_converter.py`:

```python
import pytest
from main import ascii_to_binary, binary_to_ascii

class TestAsciiToBinary:
    """Test suite for ASCII to binary conversion."""

    def test_basic_conversion(self):
        """Test basic ASCII to binary conversion."""
        assert ascii_to_binary("Hi") == "01001000 01101001"

    def test_empty_input(self):
        """Test that empty input returns empty output."""
        assert ascii_to_binary("") == ""

    def test_non_ascii_error(self):
        """Test error on non-ASCII input."""
        with pytest.raises(ValueError, match="non-ASCII"):
            ascii_to_binary("Café")
```

### Test Coverage

Aim for high coverage:

```bash
# Generate coverage report
python -m pytest tests/ --cov=main --cov-report=html

# View in browser
open htmlcov/index.html
```

Target: 90%+ coverage

### Types of Tests

1. **Unit Tests**: Test individual functions
2. **Edge Case Tests**: Test boundary conditions
3. **Error Tests**: Test error handling
4. **Integration Tests**: Test interaction between functions

---

## Pull Request Process

### Step 1: Prepare Your PR

1. **Update from upstream**:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Ensure tests pass**:
   ```bash
   python -m pytest tests/ -v
   ```

3. **Check code quality**:
   ```bash
   pip install flake8
   flake8 main.py tests/test_converter.py
   ```

### Step 2: Create Pull Request

1. Push to your fork:
   ```bash
   git push origin feature/add-hex-support
   ```

2. Go to [github.com/yourusername/binlang](https://github.com/yourusername/binlang)

3. Click "Compare & Pull Request"

4. Fill in PR template:

```markdown
## Description
Brief description of changes (2-3 sentences).

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Test addition

## Testing
How did you test this? What test cases did you add?

## Checklist
- [ ] Tests pass locally (`pytest`)
- [ ] Code follows style guide (PEP 8)
- [ ] New tests added
- [ ] Documentation updated
- [ ] No breaking changes
```

### Step 3: Review Process

- Maintainers will review your PR
- Address feedback in new commits
- Once approved, your PR will be merged

**Example feedback conversation:**

```
Reviewer: "Please add a test for the edge case when input is empty"

You: *Adds test* ✓ Done, added test_hex_to_binary_empty()

Reviewer: "Looks good! Merging now"
```

---

## Reporting Bugs

### Before You Report

- Check [existing issues](https://github.com/yourusername/binlang/issues)
- Verify on latest version
- Try to reproduce the bug

### Bug Report Template

Use this format:

```markdown
## Title
Brief title describing the bug

## Description
Clear description of what's wrong.

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen?

## Actual Behavior
What actually happened?

## Environment
- OS: Windows 10 / macOS 12 / Ubuntu 22.04
- Python Version: 3.10.5
- Binlang Version: 1.0.0

## Screenshots
[If applicable]

## Workaround
[If you found a workaround]
```

### Example Bug Report

```markdown
## Title
"Convert to Binary" crashes with empty input

## Description
When I click "Convert to Binary" with empty text, the application crashes.

## Steps to Reproduce
1. Launch Binlang
2. Click "Convert to Binary ▼" without entering text
3. Application crashes with exception

## Expected Behavior
Should display "Converted successfully" with empty output.

## Error Message
```
ValueError: Cannot convert empty string
  File main.py, line 45, in ascii_to_binary
```

## Environment
- OS: Windows 11
- Python: 3.11.0
- Binlang: 1.0.0
```

---

## Suggesting Enhancements

### Feature Request Template

```markdown
## Title
Brief description of the feature

## Description
Why would this be useful? What problem does it solve?

## Proposed Solution
How should this work?

## Alternative Approaches
Other ways to solve this?

## Example
Show the feature in action if possible.
```

### Example Feature Request

```markdown
## Title
Add support for hexadecimal conversion

## Description
Users often need to convert between hex and binary.
Currently, we only support ASCII/binary.

## Proposed Solution
Add two new buttons: "Convert to Hex" and "Convert from Hex"

## Example
Input: "FF"
Output: "11111111"
```

---

## Questions?

- **GitHub Discussions**: Ask in [Discussions](https://github.com/yourusername/binlang/discussions)
- **Issues**: Create an [Issue](https://github.com/yourusername/binlang/issues) to ask questions
- **Email**: chris@example.com

---

## Recognition

Contributors will be recognized:
- Mentioned in [README badges] (10+ contributions)
- Listed in [CONTRIBUTORS.md](CONTRIBUTORS.md)
- Featured in release notes

---

## License

By contributing, you agree that your contributions will be licensed under MIT License.

---

## Additional Resources

- [Git Flow Cheatsheet](https://danielkummer.github.io/git-flow-cheatsheet/)
- [PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Pytest Documentation](https://docs.pytest.org/)
- [GitHub Pull Request Help](https://docs.github.com/en/pull-requests)

---

Thank you for contributing to Binlang! 🚀

[⬆ Back to README](README.md)
