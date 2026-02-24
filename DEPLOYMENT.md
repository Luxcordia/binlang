# Deployment Guide

Production deployment, configuration, and advanced setup for Binlang v1.5.

## Table of Contents

- [Deployment Overview](#deployment-overview)
- [Pre-Deployment Checklist](#pre-deployment-checklist)
- [Distribution Methods](#distribution-methods)
- [Standalone Executables (PyInstaller)](#standalone-executables-pyinstaller)
- [Minimal .spec File](#minimal-spec-file)
- [CI/CD Pipeline](#cicd-pipeline)
- [Security Hardening](#security-hardening)
- [Release Checklist — v1.5 (and future releases)](#release-checklist--v15-and-future-releases)
- [Troubleshooting](#troubleshooting)

---

## Deployment Overview

Binlang can be deployed in multiple ways depending on the target audience:

| Method | Best For | Complexity |
|--------|----------|-----------|
| **Source Distribution** | Developers who know Python | Low |
| **Standalone Executable** | End users (no Python needed) | Medium |
| **Package Manager** | Linux users | Medium |
| **GitHub Release** | Public distribution | Medium |

---

## Pre-Deployment Checklist

Before deploying, verify:

- [ ] All tests pass: `python -m pytest -v`
- [ ] `APP_VERSION` in `main.py` matches the release tag
- [ ] `CHANGELOG.md` is updated with all changes
- [ ] `README.md` version badge / references are updated
- [ ] License file included and copyright year correct
- [ ] `.gitignore` is configured (no `dist/`, `build/`, `*.spec` accidental commits unless intentional)
- [ ] No secrets in codebase
- [ ] Application launches and runs correctly on the target platform(s)
- [ ] Documentation complete (INSTALLATION, USAGE, DEPLOYMENT, CONTRIBUTING)

---

## Distribution Methods

### Method 1: Source Distribution (GitHub)

Simplest method — users run directly with Python 3.7+.

```bash
# Tag the release
git tag v1.5.0
git push origin v1.5.0
```

Users install and run:
```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
python main.py          # Windows
python3 main.py         # macOS / Linux
```

---

### Method 2: Standalone Executable (PyInstaller)

Produces a single-file binary.  Users need no Python installation.
See the [Standalone Executables](#standalone-executables-pyinstaller) section below for full details.

---

### Method 3: PyPI Source Package

```python
# setup.py (minimal)
from setuptools import setup

setup(
    name="binlang",
    version="1.5.0",
    author="Luxcordia",
    description="ASCII <-> Binary Converter",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/binlang",
    py_modules=["main"],
    python_requires=">=3.7",
    entry_points={"gui_scripts": ["binlang=main:main"]},
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
    ],
)
```

Build and upload:
```bash
pip install build twine
python -m build
python -m twine upload dist/*
```

---

### Method 4: Docker (headless / CI use)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY main.py tests/ ./
RUN useradd -m binlang
USER binlang
CMD ["python", "-m", "pytest", "tests/", "-v"]
```

> Note: Running the Tkinter GUI inside Docker requires a display server (e.g. Xvfb on Linux).  Docker is best suited for running the test suite in CI rather than end-user distribution.

---

## Standalone Executables (PyInstaller)

### Prerequisites

```bash
pip install pyinstaller
```

Verify the installation:
```bash
pyinstaller --version
```

---

### Windows (Windows 10 / 11)

Run from the project root in a Command Prompt or PowerShell:

```bat
pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-win main.py
```

| Flag | Purpose |
|------|---------|
| `--noconfirm` | Overwrite the `dist/` output directory without prompting |
| `--onefile` | Bundle everything into a single `.exe` |
| `--windowed` | Suppress the console window (GUI app — no terminal needed) |
| `--name Binlang-1.5-win` | Set the output filename |

**Output:** `dist\Binlang-1.5-win.exe`

Distribute the single `.exe` file.  Users double-click to launch — no Python or any other tool required.

**Optional: add an application icon**

```bat
pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-win --icon=assets\binlang.ico main.py
```

The icon file must be `.ico` format (Windows).  If you do not have an icon, simply omit the `--icon` flag.

---

### Linux (Ubuntu, Fedora, Arch, etc.)

```bash
pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-linux main.py
```

**Output:** `dist/Binlang-1.5-linux`

Make executable and run:
```bash
chmod +x dist/Binlang-1.5-linux
./dist/Binlang-1.5-linux
```

> **Tkinter on Linux:** If PyInstaller cannot find Tkinter, install the system package first:
> ```bash
> # Debian / Ubuntu
> sudo apt-get install python3-tk
>
> # Fedora / RHEL
> sudo dnf install python3-tkinter
>
> # Arch
> sudo pacman -S tk
> ```
> Then rebuild with: `pyinstaller --noconfirm --onefile --windowed --hidden-import=tkinter --name Binlang-1.5-linux main.py`

---

### macOS

```bash
pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-mac main.py
```

**Output:** `dist/Binlang-1.5-mac`

For a proper `.app` bundle (optional):
```bash
pyinstaller --noconfirm --windowed --name Binlang-1.5 main.py
# Output: dist/Binlang-1.5.app
```

---

### Locating the Output

After a successful build:

```
project-root/
├── dist/
│   └── Binlang-1.5-win.exe     ← Windows distributable
│   └── Binlang-1.5-linux       ← Linux distributable
├── build/                       ← Temporary build artifacts (safe to delete)
└── Binlang-1.5-win.spec         ← Auto-generated spec file
```

The `build/` directory and `.spec` file can be deleted after the release.
Add them to `.gitignore` if not committing:

```
# .gitignore additions
dist/
build/
*.spec
```

---

## Minimal .spec File

For reproducible builds or CI, commit a `.spec` file.  Below is a minimal, self-contained example for **Windows**:

```python
# binlang.spec
# Usage: pyinstaller --noconfirm binlang.spec

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=['.'],
    binaries=[],
    datas=[],
    hiddenimports=['tkinter', 'tkinter.messagebox', 'tkinter.font'],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Binlang-1.5-win',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,         # Set to True if UPX is installed to compress the binary
    console=False,     # windowed mode — no terminal
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
```

For **Linux**, change `name='Binlang-1.5-linux'` and remove `codesign_identity` / `entitlements_file` lines (they are macOS-specific but harmless).

---

## CI/CD Pipeline

### GitHub Actions — test and build on every push

Create `.github/workflows/ci.yml`:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python-version: ['3.7', '3.8', '3.9', '3.10', '3.11', '3.12']

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Install test dependencies
        run: |
          python -m pip install --upgrade pip
          pip install pytest

      - name: Run tests
        run: python -m pytest tests/ -v --tb=short

  build-windows:
    needs: test
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: pip install pyinstaller
      - run: pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-win main.py
      - uses: actions/upload-artifact@v4
        with:
          name: Binlang-1.5-win
          path: dist/Binlang-1.5-win.exe

  build-linux:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - run: |
          sudo apt-get install -y python3-tk
          pip install pyinstaller
      - run: pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-linux main.py
      - uses: actions/upload-artifact@v4
        with:
          name: Binlang-1.5-linux
          path: dist/Binlang-1.5-linux
```

---

## Security Hardening

### Distribution Security

1. **Generate SHA-256 checksums** for every release binary:

   ```bash
   # Windows (PowerShell)
   Get-FileHash dist\Binlang-1.5-win.exe -Algorithm SHA256 | Select-Object Hash

   # Linux / macOS
   sha256sum dist/Binlang-1.5-linux > dist/SHA256SUMS.txt
   sha256sum dist/Binlang-1.5-mac  >> dist/SHA256SUMS.txt
   ```

2. **Publish checksums** alongside the binaries in the GitHub Release notes.

3. **Code signing** (optional — requires a code-signing certificate):

   ```bat
   # Windows
   signtool sign /f certificate.pfx /p password dist\Binlang-1.5-win.exe
   ```

### Privacy Guarantees (unchanged from v1.0)

- No telemetry
- No network access
- No files written to disk
- All data processed in-memory only

---

## Release Checklist — v1.5 (and future releases)

Use this checklist before every GitHub push and release tag.  Copy it into the GitHub Release description when publishing.

### Part 1 — Functional Tests

#### ASCII → Binary
- [ ] Single character (`A` → `01000001`)
- [ ] Short word (`Hi` → `01001000 01101001`)
- [ ] Multi-line text (newlines encoded as `00001010`)
- [ ] All printable ASCII (32–126) round-trips correctly
- [ ] Control characters (0–31, 127) round-trip correctly
- [ ] Space character encodes to `00100000`
- [ ] Empty input shows "No ASCII text to convert." error (not a crash)
- [ ] Non-ASCII character (e.g. `café`) → descriptive error with position number
- [ ] Emoji input → descriptive error

#### Binary → ASCII
- [ ] Single token (`01000001` → `A`)
- [ ] Multiple tokens separated by spaces, tabs, newlines
- [ ] Extra whitespace between tokens handled silently
- [ ] Leading / trailing whitespace ignored
- [ ] Empty input → "Input is empty" error
- [ ] Whitespace-only input → "Input is empty" error
- [ ] Token with 7 bits → error references "Token N"
- [ ] Token with 9 bits → error references "Token N"
- [ ] Token with invalid character (`0100A001`) → error references "Token N"
- [ ] Token decoding to value > 127 (`11111111`) → "code point 255" error

#### Undo / Redo / Clear
- [ ] Ctrl+Z undoes typed text in ASCII pane
- [ ] Ctrl+Z undoes typed text in Binary pane
- [ ] Ctrl+Y redo works after undo
- [ ] Clear button empties both panes and sets status to "Cleared."

### Part 2 — UI / UX Tests

#### Keyboard Shortcuts
- [ ] `Ctrl+Enter` (with focus in ASCII pane) → converts ASCII → Binary
- [ ] `Ctrl+Enter` (with focus in Binary pane) → converts ASCII → Binary
- [ ] `Ctrl+Shift+Enter` → converts Binary → ASCII
- [ ] `Ctrl+L` → clears both panes
- [ ] `Ctrl+D` → toggles dark / light theme
- [ ] Shortcuts do **not** insert stray characters into text areas

#### Theme Toggle
- [ ] Light theme: white text areas, dark-blue header, blue/green/gray buttons
- [ ] Dark theme: dark text areas, near-black header, pastel blue/green/gray buttons
- [ ] Toggle via button in header works
- [ ] Toggle via `View > Toggle Dark / Light Mode` menu works
- [ ] Toggle via `Ctrl+D` works
- [ ] Status bar recolors correctly on toggle
- [ ] All labels / pane headers recolor correctly

#### Layout & Responsiveness
- [ ] Window at minimum size (520×480): both panes visible, buttons not clipped
- [ ] Window maximized: both panes grow proportionally
- [ ] Window resized by dragging: layout adjusts fluidly, no clipping
- [ ] Scrollbars appear when text overflows either pane

#### Status Bar
- [ ] Shows `● Ready.` (idle, gray) on launch
- [ ] Shows `✔ Converted N characters to binary.` (green) on success
- [ ] Shows `✔ Decoded N bytes to ASCII text.` (green) on success
- [ ] Shows `✘ <error description>` (red) on conversion error
- [ ] Shows `● Cleared.` (gray) after clear

#### Visual Feedback
- [ ] Successful conversion briefly flashes the activated button
- [ ] About dialog opens from `Help > About…` and shows version, shortcuts, and privacy note

#### Copy / Paste
- [ ] Ctrl+C / Ctrl+V work inside each text pane
- [ ] Ctrl+A selects all text in the focused pane
- [ ] Pasting non-ASCII content into ASCII pane is accepted (conversion will reject it with a clear error)

### Part 3 — Packaging Tests

#### PyInstaller Build
- [ ] `pip install pyinstaller` succeeds
- [ ] Build command completes without errors:
  - Windows: `pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-win main.py`
  - Linux: `pyinstaller --noconfirm --onefile --windowed --name Binlang-1.5-linux main.py`
- [ ] Output binary appears in `dist/`

#### Executable Runtime
- [ ] Executable launches within a few seconds (no console flicker on Windows)
- [ ] All GUI functionality works identically to the Python source version
- [ ] Theme toggle works in the packaged binary
- [ ] Keyboard shortcuts work in the packaged binary
- [ ] About dialog shows the correct version (`1.5.0`)
- [ ] No network connections attempted at any point (verify with a firewall or network monitor)
- [ ] Closing the window exits cleanly (no lingering processes)

#### Privacy / Offline Verification
- [ ] Run executable with network disabled — behaves identically
- [ ] No files are created in the user's home directory, temp dirs, or app data after use
- [ ] Process monitor shows no outbound connections during or after operation

### Part 4 — Regression Against v1.0 Behaviour
- [ ] All 26+ unit tests in `tests/test_converter.py` still pass: `python -m pytest -v`
- [ ] No change in encoding output for any previously tested input
- [ ] Error messages for invalid input remain descriptive and positional

---

## Troubleshooting

### Executable won't start (Windows)

**Symptom:** Nothing happens on double-click, or a brief flash appears.

**Fix:** Rebuild including Tkinter explicitly:
```bat
pyinstaller --noconfirm --onefile --windowed --hidden-import=tkinter --hidden-import=tkinter.messagebox --name Binlang-1.5-win main.py
```

### Executable won't start (Linux)

**Symptom:** `libTk not found` or similar.

**Fix:**
```bash
sudo apt-get install python3-tk   # Debian / Ubuntu
pyinstaller --noconfirm --onefile --windowed --hidden-import=tkinter --name Binlang-1.5-linux main.py
```

### Executable size is large (expected)

PyInstaller bundles the Python runtime.  Typical sizes:

| Platform | Approximate size |
|----------|-----------------|
| Windows  | 15–40 MB |
| Linux    | 15–35 MB |
| macOS    | 20–45 MB |

To reduce size with UPX compression (optional):
```bash
# Install UPX: https://upx.github.io/
pyinstaller --noconfirm --onefile --windowed --upx-dir=/path/to/upx --name Binlang-1.5-win main.py
```

### Tests fail in CI/CD

1. Confirm Python version matches the matrix
2. Ensure `pytest` is installed: `pip install pytest`
3. Run locally first: `python -m pytest tests/ -v`
4. Check that `tests/__init__.py` exists (empty file is fine)

---

## Next Steps

- Read [INSTALLATION.md](INSTALLATION.md) for setup help
- Check [USAGE.md](USAGE.md) for feature documentation
- See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

---

[⬆ Back to README](README.md)
