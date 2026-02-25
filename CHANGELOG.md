# Changelog

All notable changes to Binlang will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

_No unreleased changes._

---

## [1.5.0] - 2026-02-25

### Added
- **Dark/Light Theme Toggle**: Press `Ctrl+D` or click the theme button to switch between dark and light modes
- **Keyboard Shortcuts**: 
  - `Ctrl+Enter` — Convert ASCII to Binary
  - `Ctrl+Shift+Enter` — Convert Binary to ASCII
  - `Ctrl+L` — Clear both panes
  - `Ctrl+D` — Toggle theme
- **Improved UI Layout**: Redesigned header with version display and theme toggle
- **Enhanced Status Bar**: Clearer success/error feedback with icons

### Changed
- UI now defaults to dark theme for reduced eye strain
- Improved window layout with better spacing and visual hierarchy
- Updated minimum window size for better usability

### Fixed
- Minor text wrapping issues in binary output pane
- Status bar message persistence between operations

---

## [1.0.0] - 2025-02-24

### Added

#### Core Features
- Bidirectional ASCII ↔ Binary conversion
- Strict ASCII validation (characters 0-127 only)
- 8-bit binary representation with space-separated format
- Comprehensive input validation with position-based error reporting

#### User Interface
- Tkinter-based GUI with dual text areas
- Convert to Binary and Convert to Text buttons
- Clear button for instant reset
- Status bar with real-time feedback (error/success messages)
- Undo/Redo support (Ctrl+Z/Ctrl+Y)
- Text wrapping at word boundaries
- Resizable window (640x560 default, 480x420 minimum)
- Menu bar with Help → About dialog

#### Testing & Quality
- 26+ comprehensive unit tests
- Edge case coverage (null character, DEL character, control characters)
- Roundtrip testing (conversion verification)
- Full error handling validation
- 90%+ code coverage

#### Documentation
- Comprehensive README.md with features and usage
- INSTALLATION.md with platform-specific setup (Windows, macOS, Linux)
- USAGE.md with examples, keyboard shortcuts, and troubleshooting
- DEPLOYMENT.md with production deployment strategies
- CONTRIBUTING.md with contribution guidelines
- LICENSE file (MIT)
- .gitignore for Python projects
- GitHub Actions workflow for CI/CD
- Inline code documentation and docstrings

#### Project Organization
- Clean folder structure
- Pure Python implementation (no external dependencies)
- Standard library only (Tkinter built-in)
- Python 3.7+ compatibility
- Cross-platform support (Windows, macOS, Linux)

### Features

#### ASCII to Binary Conversion
- Input: Any ASCII text (0-127)
- Output: Space-separated 8-bit binary bytes
- Example: "Hi" → "01001000 01101001"
- Error: Position-based error reporting for non-ASCII

#### Binary to ASCII Conversion
- Input: 8-bit binary tokens, any whitespace separated
- Output: ASCII text
- Example: "01001000 01101001" → "Hi"
- Error: Token-level validation and detailed error messages

#### GUI Features
- Real-time conversion feedback
- Status messages (success/error in status bar)
- Undo/Redo support
- Copy/Paste support
- Select All/Delete operations
- Text scrolling for large inputs

#### Privacy & Security
- 100% offline operation
- No external network access
- No telemetry or tracking
- No data persistence
- In-memory processing only
- No background tasks

### Technical Details

#### Supported Characters
- All standard ASCII (0-127)
- Printable characters
- Control characters (including CR, LF, Tab, etc.)
- Special characters and symbols

#### Validation Rules
- ASCII to Binary: Rejects non-ASCII (characters > 127)
- Binary to ASCII: Requires exactly 8 bits per token
- Error reporting with character/token position
- Flexible whitespace handling in binary input

#### Performance
- Startup time: < 1 second
- Conversion speed: Instant (< 100ms for typical inputs)
- Memory usage: ~20 MB base
- CPU usage: Minimal (event-driven GUI)

### Known Issues
- No known issues in v1.0.0

### Future Roadmap
- [ ] Hexadecimal conversion support
- [ ] Multiple encoding formats (UTF-8, ASCII variants)
- [ ] File export functionality
- [ ] Batch processing mode
- [ ] Command-line interface (CLI)
- [x] Dark theme support ✓ (Added in v1.5.0)
- [ ] Internationalization (i18n)
- [ ] Preferences/settings window

---

## Installation

See [INSTALLATION.md](INSTALLATION.md) for detailed setup instructions.

Quick start:
```bash
git clone https://github.com/Luxcordia/binlang.git
cd binlang
python main.py
```

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.

---

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file.

---

## Links

- **Repository**: https://github.com/Luxcordia/binlang
- **Issue Tracker**: https://github.com/Luxcordia/binlang/issues
- **Discussions**: https://github.com/Luxcordia/binlang/discussions

---
