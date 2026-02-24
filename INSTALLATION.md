# Installation Guide

Complete installation instructions for Binlang across all platforms.

## Table of Contents

- [System Requirements](#system-requirements)
- [Quick Install](#quick-install)
- [Platform-Specific Instructions](#platform-specific-instructions)
  - [Windows](#windows)
  - [macOS](#macos)
  - [Linux](#linux)
- [Verification](#verification)
- [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements

| Component | Requirement |
|-----------|------------|
| **Operating System** | Windows 7+, macOS 10.10+, Linux (any modern distro) |
| **Python Version** | 3.7 or higher |
| **RAM** | 512 MB (recommended 2 GB) |
| **Disk Space** | ~50 MB |
| **GUI Framework** | Tkinter (included with Python) |

### Recommended Setup

| Component | Recommendation |
|-----------|---|
| **Python Version** | 3.10 or higher |
| **RAM** | 4 GB or more |
| **Storage** | SSD preferred for faster startup |

---

## Quick Install

### 1. Install Python

Check if Python is already installed:

```bash
python --version
```

or on macOS/Linux:

```bash
python3 --version
```

If Python isn't installed, visit [python.org](https://www.python.org/downloads/) and download Python 3.10 or higher.

### 2. Clone the Repository

```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
```

### 3. Run the Application

```bash
python main.py
```

or on macOS/Linux:

```bash
python3 main.py
```

**That's it!** The application will launch immediately.

---

## Platform-Specific Instructions

### Windows

#### Step 1: Install Python

1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Click **"Download Python 3.X.X"** (latest version)
3. Run the installer
4. **Important**: Check the box **"Add Python to PATH"**
5. Click "Install Now"

#### Step 2: Verify Python Installation

Open Command Prompt (Win+R, type `cmd`, press Enter):

```cmd
python --version
```

You should see: `Python 3.X.X`

If not found, restart your computer or add Python to PATH manually:

1. Open **Environment Variables** (Win+R → `sysdm.cpl`)
2. Click "Environment Variables" button
3. Under "System variables", select "Path" and click "Edit"
4. Click "New" and add: `C:\Users\YourUsername\AppData\Local\Programs\Python\Python310\`
5. Click OK and restart Command Prompt

#### Step 3: Clone Repository

Open Command Prompt and run:

```cmd
git clone https://github.com/yourusername/binlang.git
cd binlang
```

If `git` is not recognized, install Git from [git-scm.com](https://git-scm.com/download/win)

#### Step 4: Run Application

```cmd
python main.py
```

The application window should appear within 1-2 seconds.

#### Step 5: Create Desktop Shortcut (Optional)

1. Right-click desktop → New → Shortcut
2. Enter location: `python.exe C:\path\to\binlang\main.py`
3. Name it "Binlang"
4. Click Finish

---

### macOS

#### Step 1: Install Python

macOS comes with Python, but it's often an older version. Install a newer version:

**Option A: Using Homebrew (Recommended)**

```bash
# First, install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.10 or higher
brew install python@3.11
```

**Option B: Direct Download**

Visit [python.org/downloads/macos](https://www.python.org/downloads/macos/) and download the macOS installer.

#### Step 2: Verify Python Installation

Open Terminal and run:

```bash
python3 --version
```

You should see: `Python 3.X.X`

#### Step 3: Clone Repository

```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
```

#### Step 4: Run Application

```bash
python3 main.py
```

#### Step 5: Create Application Shortcut (Optional)

Create a shell script to launch the app:

```bash
nano ~/bin/binlang
```

Add:

```bash
#!/bin/bash
cd /path/to/binlang
python3 main.py
```

Make it executable:

```bash
chmod +x ~/bin/binlang
```

Now run from anywhere with `binlang`.

---

### Linux

Linux installation varies by distribution. Here are instructions for major distributions:

#### Ubuntu/Debian

**Step 1: Install Python**

```bash
sudo apt update
sudo apt install python3 python3-tk python3-pip
```

**Step 2: Verify Installation**

```bash
python3 --version
```

**Step 3: Clone and Run**

```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
python3 main.py
```

---

#### Fedora/RHEL

**Step 1: Install Python**

```bash
sudo dnf install python3 python3-tkinter python3-pip
```

**Step 2: Verify Installation**

```bash
python3 --version
```

**Step 3: Clone and Run**

```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
python3 main.py
```

---

#### Arch Linux

**Step 1: Install Python**

```bash
sudo pacman -S python tk
```

**Step 2: Verify Installation**

```bash
python --version
```

**Step 3: Clone and Run**

```bash
git clone https://github.com/yourusername/binlang.git
cd binlang
python main.py
```

---

#### Generic Linux (Any Distribution)

If your distribution isn't listed above, install from source:

```bash
curl https://www.python.org/ftp/python/3.11.0/Python-3.11.0.tar.xz | tar xJ
cd Python-3.11.0
./configure
make
sudo make install
```

Then verify:

```bash
python3 --version
python3 main.py
```

---

## Verification

After installation, verify everything works correctly:

### Test 1: Run the Application

```bash
python3 main.py  # or python on Windows
```

**Expected**: Application window opens within 1-2 seconds

### Test 2: Run Unit Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: All tests pass (26+ test cases)

### Test 3: Quick Conversion

1. Type `Hello` in the left panel
2. Click "Convert to Binary ▼"
3. Right panel should show: `01001000 01100101 01101100 01101100 01101111`
4. Click "^ Convert to Text"
5. Left panel should show: `Hello`

If all three tests pass, your installation is complete!

---

## Troubleshooting

### Issue: "python: command not found" or "python3: command not found"

**Solution**:
- **Windows**: Python is not in PATH. Reinstall Python and check "Add Python to PATH"
- **macOS/Linux**: Try `python3` instead of `python`. Or install Python via package manager (see platform instructions)

### Issue: "ModuleNotFoundError: No module named 'tkinter'"

**Solution**:

**Windows**: Tkinter is usually included. Reinstall Python and ensure "tcl/tk" is selected in the installer.

**macOS**:
```bash
brew install python-tk
```

**Ubuntu/Debian**:
```bash
sudo apt install python3-tk
```

**Fedora**:
```bash
sudo dnf install python3-tkinter
```

### Issue: Application Launches But No Window Appears

**Solution**:
- Wait 2-3 seconds (GUI rendering may be slow on some systems)
- Check taskbar for a minimized window
- Try running with slightly longer timeout:
  ```bash
  timeout 5 python3 main.py
  ```

### Issue: Crashes After Launching

**Solution**:
1. Verify Python version: `python3 --version` (must be 3.7+)
2. Verify Tkinter: `python3 -m tkinter` (should show small test window)
3. Check for conflicting Python installations
4. Try running as administrator (Windows)

### Issue: Git Clone Not Working

**Solution**:
- Install Git: [git-scm.com](https://git-scm.com/download)
- Or download as ZIP: Click "Code" button on GitHub → "Download ZIP"

### Issue: Tests Fail

**Solution**:
```bash
# Install pytest if necessary
pip install pytest

# Run tests with verbose output
python3 -m pytest tests/ -v

# Run specific test
python3 -m pytest tests/test_converter.py::test_ascii_to_binary -v
```

### Issue: Slow Startup on First Run

**Normal** - Python caches may need to be generated. Subsequent runs will be faster.

### Issue: Permission Denied (Linux/macOS)

**Solution**:
```bash
chmod +x main.py
./main.py
```

---

## Advanced Setup

### Virtual Environment (Optional)

For isolated Python environment:

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Run application
python main.py

# Deactivate when done
deactivate
```

### Docker Setup (Optional)

Run Binlang in a Docker container:

1. Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . /app

CMD ["python", "main.py"]
```

2. Build and run:
```bash
docker build -t binlang .
docker run -it binlang
```

**Note**: GUI mode requires additional X11 forwarding setup.

---

## Next Steps

- Read [USAGE.md](USAGE.md) for feature documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production setup
- See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

---

[⬆ Back to README](README.md)
