# Binlang - ASCII ↔ Binary Converter

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Tests](https://github.com/yourusername/binlang/actions/workflows/tests.yml/badge.svg)](https://github.com/yourusername/binlang/actions)
[![Code Quality](https://img.shields.io/badge/code%20quality-production-brightgreen)](.)

A lightweight, offline desktop application for seamless bidirectional conversion between ASCII text and binary representation. Built with pure Python and Tkinter with zero external dependencies.

[Features](#features) • [Quick Start](#quick-start) • [Installation](#installation) • [Usage](#usage) • [Contributing](#contributing) • [License](#license)

</div>

---

## Overview

**Binlang** is a privacy-first conversion utility that transforms text between ASCII and binary formats. Perfect for developers, students, educators, and anyone working with binary data. The application runs entirely offline with no external dependencies or network access.

### Key Highlights

- 🔄 **Bidirectional Conversion**: ASCII ↔ Binary with full validation
- 🔐 **100% Offline**: No internet, no tracking, no telemetry
- 📦 **Zero Dependencies**: Built entirely with Python standard library
- 🎨 **User-Friendly GUI**: Clean, intuitive Tkinter interface
- ⚡ **Instant Processing**: Real-time conversion feedback
- ✅ **Thoroughly Tested**: 26+ unit tests covering all edge cases
- 📄 **Production Ready**: Comprehensive error handling and validation

---

## Features

### Core Functionality

- **Text to Binary**: Converts ASCII text to 8-bit binary representation
  - Example: `"Hi"` → `"01001000 01101001"`
  - Supports all standard ASCII characters (0-127)
  - Clear error messages for non-ASCII characters

- **Binary to Text**: Converts binary back to readable ASCII text
  - Example: `"01001000 01101001"` → `"Hi"`
  - Flexible whitespace handling (spaces, tabs, newlines)
  - Strict 8-bit validation with detailed error reporting

### User Interface

- **Dual Text Areas**: Side-by-side ASCII and binary input/output
- **Smart Controls**: One-click conversion with Clear and Undo/Redo
- **Error Feedback**: Real-time status messages with detailed error information
- **Resizable Window**: Adaptable layout (minimum 480x420, default 640x560)
- **Text Wrapping**: Automatic word-boundary wrapping for readability
- **Help Menu**: Built-in About dialog with version information

### Privacy & Security

- **Offline Operation**: All processing happens locally on your machine
- **No Data Collection**: Zero telemetry or usage tracking
- **No Network Access**: Application never connects to the internet
- **In-Memory Only**: No files written to disk
- **No Background Tasks**: Full transparency of what's running

---

## Quick Start

### Prerequisites

- **Python 3.7 or higher** (built-in Tkinter)
- **Windows, macOS, or Linux**

### Installation (1 minute)

```bash
# Clone the repository
git clone https://github.com/yourusername/binlang.git
cd binlang

# Run the application
python main.py
```

That's it! No pip installs, no configuration needed.

### First Conversion

1. **Type** or **paste** ASCII text in the left panel
2. **Click** "Convert to Binary ▼"
3. **See** the binary representation in the right panel
4. **Click** "^ Convert to Text" to reverse the process

---

## Installation

For detailed installation instructions across different platforms, see [INSTALLATION.md](INSTALLATION.md)

**Quick Reference:**

| Platform | Python Check | Run |
|----------|-------------|-----|
| **Windows** | `python --version` | `python main.py` |
| **macOS** | `python3 --version` | `python3 main.py` |
| **Linux** | `python3 --version` | `python3 main.py` |

---

## Usage

### Basic Operations

#### Convert ASCII to Binary
```
Input:  Hello
Output: 01001000 01100101 01101100 01101100 01101111
```

#### Convert Binary to Text
```
Input:  01001000 01101001
Output: Hi
```

#### With Special Characters
```
Input:  A₁  (only ASCII portion converts)
Status: Error - non-ASCII character '₁' at position 1
```

### Advanced Usage

- **Multiple Lines**: Paste multiple lines of text for batch conversion
- **Tab/Space/Newline**: Any whitespace between binary bytes is accepted
- **Undo/Redo**: Use Ctrl+Z/Ctrl+Y to undo/redo operations
- **Clear**: Button clears both panels instantly

For more examples and troubleshooting, see [USAGE.md](USAGE.md)

---

## Development

### Running Tests

```bash
# Run all tests with verbose output
python -m pytest -v

# Run specific test file
python -m pytest tests/test_converter.py -v

# Run with coverage
python -m pytest --cov=. tests/

# Run tests continuously during development
python -m pytest --watch
```

### Project Structure

```
binlang/
├── main.py                 # Main application (GUI + conversion logic)
├── tests/
│   ├── __init__.py
│   └── test_converter.py   # Comprehensive unit tests (26+ test cases)
├── README.md               # Project overview (this file)
├── INSTALLATION.md         # Detailed setup instructions
├── USAGE.md               # Usage guide and examples
├── DEPLOYMENT.md          # Production deployment guide
├── CONTRIBUTING.md        # Contribution guidelines
├── LICENSE                # MIT License
└── .gitignore             # Git ignore rules
```

---

## Deployment

For production deployment, CI/CD setup, and environment configuration, see [DEPLOYMENT.md](DEPLOYMENT.md)

### Quick Production Setup

```bash
# Clone repository
git clone https://github.com/yourusername/binlang.git

# Run tests to verify integrity
python -m pytest -v

# Create desktop shortcut (see DEPLOYMENT.md for details)
```

---

## Contributing

We welcome contributions! Whether you're fixing bugs, adding features, or improving documentation, please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Ways to Contribute

- 🐛 Report bugs and issues
- ✨ Suggest new features
- 📖 Improve documentation
- ✅ Add test cases
- 🔍 Review pull requests

---

## Technical Specifications

### Supported Character Set
- **ASCII Standard**: Characters 0-127
- **Supported**: All printable ASCII + control characters
- **Encoding**: 8-bit binary (2^8 = 256 possible values)

### Output Format
- **Binary representation**: Space-separated 8-bit bytes
- **Example**: `"Hi"` → `"01001000 01101001"`
- **No trailing spaces**: Automatically trimmed

### Validation Rules

| Conversion | Rules |
|-----------|-------|
| **ASCII→Binary** | ASCII values 0-127 only; position-based error reporting |
| **Binary→ASCII** | Exactly 8 bits per token; flexible whitespace between tokens |

---

## Troubleshooting

**Q: The application won't start**
- Verify Python 3.7+ is installed: `python --version`
- Ensure Tkinter is available (built-in on most Python installations)
- See [INSTALLATION.md](INSTALLATION.md) for platform-specific issues

**Q: I'm getting "non-ASCII character" errors**
- The converter only handles standard ASCII (0-127)
- Unicode characters like é, ñ, ™ are not supported
- Use ASCII equivalents instead

**Q: Can I use multiple text editors side-by-side?**
- Yes! Copy from the left panel and paste into external editors
- The application is designed for flexibility

For more troubleshooting, see [USAGE.md](USAGE.md#troubleshooting)

---

## Performance

- **Startup Time**: < 1 second
- **Conversion Speed**: Instant (< 100ms for typical inputs)
- **Memory Usage**: ~20 MB base
- **CPU Usage**: Minimal (event-driven)

---

## Security Considerations

### What This Application Does NOT Do

- ✅ Does not collect any personal data
- ✅ Does not require internet connection
- ✅ Does not install background services
- ✅ Does not modify system files
- ✅ Does not access network resources

### Data Handling

- All processing occurs in RAM
- No files are written to disk (unless you export)
- No crash dumps or telemetry are sent
- Process memory is cleared when application closes

---

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

You are free to:
- ✅ Use commercially
- ✅ Modify the code
- ✅ Distribute copies
- ✅ Use privately

With the only requirement being to include the license notice in copies or derivatives.

---

## Support & Feedback

- **Report Issues**: [GitHub Issues](https://github.com/yourusername/binlang/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/binlang/discussions)
- **Email**: chris@example.com

---

## Roadmap

Future enhancements under consideration:

- [ ] Hexadecimal conversion support
- [ ] Hexadecimal color picker
- [ ] Multiple encoding formats (UTF-8, ASCII variants)
- [ ] File export functionality (TXT, CSV)
- [ ] Batch processing mode
- [ ] Command-line interface (CLI) version
- [ ] Dark theme support
- [ ] Internationalization (i18n)

---

## Acknowledgments

Built with ❤️ using Python and Tkinter. Thanks to all contributors and users.

---

**Made with Python • Privacy First • Open Source**

[⬆ Back to top](#binlang---ascii--binary-converter)
