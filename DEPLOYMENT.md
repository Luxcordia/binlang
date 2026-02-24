# Deployment Guide

Production deployment, configuration, and advanced setup for Binlang.

## Table of Contents

- [Deployment Overview](#deployment-overview)
- [Pre-Deployment Checklist](#pre-deployment-checklist)
- [Distribution Methods](#distribution-methods)
- [Standalone Executables](#standalone-executables)
- [CI/CD Pipeline](#cicd-pipeline)
- [Environment Configuration](#environment-configuration)
- [Security Hardening](#security-hardening)
- [Monitoring & Updates](#monitoring--updates)
- [Troubleshooting](#troubleshooting)

---

## Deployment Overview

Binlang can be deployed in multiple ways depending on your target audience:

| Method | Best For | Complexity |
|--------|----------|-----------|
| **Source Distribution** | Developers who know Python | Low |
| **Standalone Executable** | End users (no Python needed) | Medium |
| **Package Manager** | Linux users | Medium |
| **Docker** | Container environments | Medium |
| **GitHub Release** | Public distribution | Medium |

---

## Pre-Deployment Checklist

Before deploying, ensure:

- [ ] All tests pass: `python -m pytest -v`
- [ ] Code reviewed for security issues
- [ ] Version number updated in `main.py`
- [ ] README.md is up-to-date
- [ ] License file included
- [ ] .gitignore properly configured
- [ ] No secrets in codebase (.env not committed)
- [ ] Application runs on target platforms
- [ ] Documentation complete
- [ ] CHANGELOG updated

---

## Distribution Methods

### Method 1: Source Distribution (GitHub)

Simplest method for developers.

**Steps:**

1. **Initialize Git Repository**
```bash
git init
git add .
git commit -m "Initial commit: Binlang v1.0.0"
```

2. **Create GitHub Repository**
   - Go to [github.com/new](https://github.com/new)
   - Name: `binlang`
   - Description: "ASCII ↔ Binary Converter"
   - Make Public
   - Click "Create"

3. **Push to GitHub**
```bash
git remote add origin https://github.com/yourusername/binlang.git
git branch -M main
git push -u origin main
```

4. **Create Release** (optional)
```bash
git tag v1.0.0
git push origin v1.0.0
```

**Distribution**: Users clone and run:
```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
python main.py
```

---

### Method 2: Package Distribution (PyPI)

Distribute via Python Package Index (pip install).

**Step 1: Create setup.py**

```python
from setuptools import setup, find_packages

setup(
    name="binlang",
    version="1.0.0",
    author="Chris",
    author_email="chris@example.com",
    description="ASCII ↔ Binary Converter",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/binlang",
    packages=find_packages(),
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "binlang=main:main",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
```

**Step 2: Build Package**

```bash
pip install build twine
python -m build
```

**Step 3: Upload to PyPI**

```bash
python -m twine upload dist/*
```

**Distribution**: Users install with:
```bash
pip install binlang
binlang
```

---

### Method 3: Standalone Executable

Create `.exe` (Windows), `.app` (macOS), or binary (Linux) without Python dependency.

**Tools Available:**
- `PyInstaller` - Most popular
- `cx_Freeze` - Cross-platform
- `py2exe` - Windows only
- `py2app` - macOS only

**Using PyInstaller:**

```bash
# Install PyInstaller
pip install pyinstaller

# Create standalone executable
pyinstaller --onefile --windowed --icon=binlang.ico main.py
```

**Output**: `dist/main.exe` (Windows) or `dist/main` (Linux/macOS)

**Distribution**: Just give users the `.exe` file - no Python installation needed!

---

### Method 4: Docker Container

Package for deployment in container environments.

**Create Dockerfile:**

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Copy application files
COPY main.py /app/
COPY tests/ /app/tests/
COPY README.md LICENSE /app/

# Run as non-root user
RUN useradd -m binlang
USER binlang

# Default command
CMD ["python", "main.py"]
```

**Build and Run:**

```bash
# Build image
docker build -t binlang:1.0.0 .

# Run container
docker run -it binlang:1.0.0
```

---

### Method 5: Linux Package (apt/yum)

Create `.deb` (Debian/Ubuntu) or `.rpm` (Fedora/RHEL) package.

**Using fpm (easiest method):**

```bash
pip install fpm-cookery

# Create .deb
fpm -s python -t deb main.py

# Create .rpm
fpm -s python -t rpm main.py
```

---

## Standalone Executables

### Creating Windows .exe

**Step-by-Step:**

```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Create icon file (optional - use .ico format)
# Download or create binlang.ico

# 3. Build executable
pyinstaller --onefile --windowed --icon=binlang.ico --name="Binlang" main.py

# 4. Find executable
# Location: dist/Binlang.exe
```

**Distribution**: Simply distributing `Binlang.exe` - user double-clicks to run!

### Creating macOS .app

```bash
# 1. Install py2app
pip install py2app

# 2. Setup configuration
python setup.py py2app -A

# 3. Find .app bundle
# Location: dist/Binlang.app
```

### Creating Linux Binary

```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Build binary
pyinstaller --onefile --name binlang main.py

# 3. Find binary
# Location: dist/binlang
```

---

## CI/CD Pipeline

### GitHub Actions Workflow

Create `.github/workflows/tests.yml`:

```yaml
name: Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python-version: ['3.7', '3.8', '3.9', '3.10', '3.11']

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install pytest

    - name: Run tests
      run: |
        python -m pytest tests/ -v --tb=short

    - name: Check code quality
      run: |
        pip install flake8
        flake8 main.py --max-line-length=100 --count --statistics

  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Build distribution
      run: |
        pip install build
        python -m build

    - name: Upload artifacts
      uses: actions/upload-artifact@v3
      with:
        name: distributions
        path: dist/
```

**Features:**
- Runs tests on multiple Python versions (3.7-3.11)
- Tests on all major OS (Windows, macOS, Linux)
- Code quality checks
- Automatic artifact building

---

## Environment Configuration

### Configuration File (Optional)

Create `config.ini`:

```ini
[APP]
version = 1.0.0
title = Binlang - ASCII Binary Converter
author = Chris

[GUI]
window_width = 640
window_height = 560
min_width = 480
min_height = 420
theme = default

[BEHAVIOR]
auto_save = false
confirm_clear = true
show_tips = true
```

### Environment Variables

Create `.env.example` (for reference):

```bash
# Application settings
BINLANG_TITLE="Binlang v1.0.0"
BINLANG_THEME="light"
BINLANG_LOG_LEVEL="INFO"

# Development
DEBUG=false
TEST_MODE=false
```

---

## Security Hardening

### Code Security

1. **No Hardcoded Secrets**
   - Never commit API keys, passwords
   - Use .env files (excluded from git)

2. **Input Validation**
   - Already implemented (validates ASCII/binary)
   - Prevents injection attacks

3. **Dependency Scanning**
   ```bash
   pip install safety
   safety check
   ```

4. **Code Analysis**
   ```bash
   pip install bandit
   bandit -r . -ll  # Check for security issues
   ```

### Distribution Security

1. **Code Signing** (Optional for .exe)
   ```bash
   # Sign Windows .exe
   signtool sign /f certificate.pfx dist/Binlang.exe
   ```

2. **Hash Verification**
   ```bash
   # Create checksums
   sha256sum dist/Binlang.exe > SHA256.txt
   ```

3. **HTTPS Distribution**
   - Always upload releases to HTTPS GitHub
   - Don't use HTTP for downloads

### User Privacy

- ✓ No telemetry
- ✓ No analytics tracking
- ✓ No data transmission
- ✓ Offline-only operation
- ✓ No cache/database files

---

## Monitoring & Updates

### Version Management

Update version in `main.py`:

```python
VERSION = "1.0.0"  # Increment for releases
```

### Release Checklist

Before each release:

1. **Bump Version**
   ```bash
   # Update VERSION variable
   # Update README.md version reference
   ```

2. **Run Full Test Suite**
   ```bash
   python -m pytest tests/ -v --cov
   ```

3. **Update CHANGELOG**
   ```
   ## [1.1.0] - 2025-02-24
   ### Added
   - New feature X
   ### Fixed
   - Bug Y
   ```

4. **Create GitHub Release**
   ```bash
   git tag v1.1.0
   git push origin v1.1.0

   # On GitHub: Releases → Create Release
   # Upload: Binaries, source code, checksums
   ```

### Update Mechanism

Users can keep current and check:

```bash
# Check for updates
git pull origin main

# Or reinstall via pip
pip install --upgrade binlang
```

---

## Troubleshooting

### Issue: Executable won't start

**Cause**: Missing Tkinter library

**Solution**:
```bash
# Rebuild including Tkinter
pyinstaller --onefile --hidden-import=tkinter main.py
```

### Issue: Large executable

**Typical size**: ~50-100 MB with PyInstaller

**To reduce:**
```bash
# Use UPX compression
pyinstaller --upx-dir=/path/to/upx main.py
```

### Issue: Tests fail in CI/CD

**Solution**:
1. Check Python version matches
2. Install test dependencies
3. Run locally first

### Issue: GitHub Actions timeout

**Solution**:
```yaml
jobs:
  test:
    timeout-minutes: 10  # Increase timeout
```

---

## Production Deployment Checklist

- [ ] All tests passing on all Python versions
- [ ] Code reviewed and approved
- [ ] Security audit completed
- [ ] Documentation updated
- [ ] Version bumped
- [ ] CHANGELOG updated
- [ ] Binaries built and tested
- [ ] Checksums generated
- [ ] GitHub release created
- [ ] Release announcement (optional)
- [ ] Monitor for issues/feedback

---

## Advanced: Continuous Deployment

Auto-deploy on GitHub release:

```yaml
name: Deploy on Release

on:
  release:
    types: [published]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3

    - name: Build artifacts
      run: |
        pip install build
        python -m build

    - name: Upload to GitHub Release
      uses: actions/upload-release-asset@v1
      env:
        GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
      with:
        upload_url: ${{ github.event.release.upload_url }}
        asset_path: ./dist/binlang-1.0.0.tar.gz
        asset_name: binlang-1.0.0.tar.gz
        asset_content_type: application/octet-stream
```

---

## Next Steps

- Read [INSTALLATION.md](INSTALLATION.md) for setup help
- Check [USAGE.md](USAGE.md) for feature documentation
- See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

---

[⬆ Back to README](README.md)
