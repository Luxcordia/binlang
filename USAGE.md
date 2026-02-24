# Usage Guide

Comprehensive guide to using Binlang v1.5 for ASCII-Binary conversion.

## Table of Contents

- [Getting Started](#getting-started)
- [Basic Operations](#basic-operations)
- [Advanced Features](#advanced-features)
- [Examples](#examples)
- [Keyboard Shortcuts](#keyboard-shortcuts)
- [Dark / Light Theme](#dark--light-theme)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

---

## Getting Started

### Launching the Application

```bash
python main.py        # Windows
python3 main.py       # macOS/Linux
```

The application window opens with a dark-blue header, two text panes (ASCII on top, Binary below), a button toolbar, and a status bar.

### Window Layout

```
┌─ Binlang 1.5.0 — ASCII ↔ Binary Converter ──────────────── [🌙 Dark] ─┐
│  (dark-blue header)                                                      │
├──────────────────────────────────────────────────────────────────────────┤
│  ASCII Text                                                              │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  (monospaced text area, scrollable)                         [↕] │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│     [▼ To Binary  Ctrl+↵]   [▲ To Text  ⇧+Ctrl+↵]   [Clear  Ctrl+L]  │
│                                                                          │
│  Binary                                                                  │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  (monospaced text area, scrollable)                         [↕] │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ● Ready.                                                               │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## Basic Operations

### Operation 1: ASCII to Binary

Convert readable text to binary representation.

**Steps:**
1. Click or focus the **left (ASCII)** text area
2. Type or paste your text
3. Click **"Convert to Binary ▼"** button
4. Result appears in the right (Binary) panel
5. Status bar shows: "✓ Converted successfully"

**Example:**
```
Input (left):  Hi
Output (right): 01001000 01101001
```

---

### Operation 2: Binary to ASCII

Convert binary back to readable text.

**Steps:**
1. Click or focus the **right (Binary)** text area
2. Paste or type binary (space-separated 8-bit bytes)
3. Click **"^ Convert to Text"** button
4. Result appears in the left (ASCII) panel
5. Status bar shows: "✓ Converted successfully"

**Example:**
```
Input (right):  01001000 01101001
Output (left):  Hi
```

---

### Operation 3: Clear All

Clear both text areas at once.

**Steps:**
1. Click **"Clear"** button
2. Both panels empty immediately
3. Status bar shows: "Cleared"

Or use keyboard shortcut: **Ctrl+A** then **Delete** (in either panel)

---

## Advanced Features

### Undo & Redo

Undo or redo your last actions:

- **Undo**: Press **Ctrl+Z**
- **Redo**: Press **Ctrl+Y**

Works for text edits and conversions.

---

### Text Selection & Copy

Standard text operations work:

- **Select All**: Ctrl+A (in focused panel)
- **Copy**: Ctrl+C
- **Paste**: Ctrl+V
- **Cut**: Ctrl+X

Useful for copying results to other applications.

---

### Multiple Lines

Convert multiple lines at once:

**ASCII to Binary (multiple lines):**
```
Input:
Line1
Line2

Output:
01001100 01101001 01101110 01100101 00110001
01001100 01101001 01101110 01100101 00110010
```

Each line converts independently, maintaining line breaks.

---

### Flexible Whitespace

Binary input accepts any whitespace between bytes:

**Valid Formats:**
```
01001000 01101001                    # Spaces
01001000  01101001                   # Multiple spaces
01001000	01101001                   # Tab character
01001000
01101001                             # New line
01001000,01101001                    # NOT valid (comma not accepted)
```

---

### Copy-Paste Workflow

Typical workflow with external applications:

1. Copy text from web browser: **Ctrl+C**
2. Click Binlang window (left panel)
3. Paste: **Ctrl+V**
4. Click: **"Convert to Binary ▼"**
5. Select result: **Ctrl+A**
6. Copy: **Ctrl+C**
7. Paste into document/email

---

## Examples

### Example 1: Convert Your Name

```
Input:  "Chris"
Process: ASCII to Binary
Output: 01000011 01110010 01101001 01110011
```

Binary breakdown:
- 'C' → 01000011
- 'r' → 01110010
- 'i' → 01101001
- 's' → 01110011

---

### Example 2: Special Characters

```
Input:  "Hello!"
Process: ASCII to Binary
Output: 01001000 01100101 01101100 01101100 01101111 00100001
```

The exclamation mark (!) = 00100001 in binary

---

### Example 3: Numbers & Symbols

```
Input:  "123!@#"
Process: ASCII to Binary
Output: 00110001 00110010 00110011 00100001 01000000 00100011
```

Mapping:
- '1' → 00110001
- '2' → 00110010
- '3' → 00110011
- '!' → 00100001
- '@' → 01000000
- '#' → 00100011

---

### Example 4: Spaces & Whitespace

```
Input:  "Hi There"
Process: ASCII to Binary
Output: 01001000 01101001 00100000 01010100 01101000 01100101 01110010 01100101
```

Notice the space character: 00100000

---

### Example 5: Tab Character

```
Input:  "Hello\tWorld" (where \t is an actual tab)
Process: ASCII to Binary
Output: 01001000 01100101 01101100 01101100 01101111 00001001 01010111 01101111 01110010 01101100 01100100
```

Tab character (9) = 00001001

---

### Example 6: Empty Input

```
Input:  "" (empty string)
Process: ASCII to Binary
Output: "" (empty result)
Status: ✓ Converted successfully
```

Empty input produces empty output (no error).

---

### Example 7: Binary to Text Verification

Verify a conversion is correct by reversing it:

```
Step 1: "Hello" → ASCII to Binary
Output: 01001000 01100101 01101100 01101100 01101111

Step 2: Copy binary, paste into right panel
Step 3: Click "^ Convert to Text"
Output: "Hello" (matches original!)
```

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| **Ctrl+Enter** | Convert ASCII → Binary (from either pane) |
| **Ctrl+Shift+Enter** | Convert Binary → ASCII (from either pane) |
| **Ctrl+L** | Clear both panes |
| **Ctrl+D** | Toggle dark / light theme |
| **Ctrl+Z** | Undo last change in focused pane |
| **Ctrl+Y** | Redo last change in focused pane |
| **Ctrl+A** | Select all text in focused pane |
| **Ctrl+C** | Copy selected text |
| **Ctrl+X** | Cut selected text |
| **Ctrl+V** | Paste text |
| **Delete** | Delete selected text |
| **Backspace** | Delete character before cursor |

> **Tip:** `Ctrl+Enter` is the fastest way to convert — type your text and press `Ctrl+Enter` without reaching for the mouse.

---

## Dark / Light Theme

Binlang v1.5 ships with a built-in dark and light theme.

**Toggle methods (all three work):**
- Click the **`🌙 Dark` / `☀ Light`** button in the top-right corner of the header
- Use the menu: **`View > Toggle Dark / Light Mode`**
- Press **`Ctrl+D`** from anywhere in the app

**Light theme** — white text areas, dark-blue header, blue and green action buttons.

**Dark theme** — deep-navy text areas, near-black header, pastel blue and green buttons.

All colors — text, buttons, labels, pane headers, and status bar — update instantly when you switch.

---

## Error Handling

### Error: Non-ASCII Character

```
Input:  "Café"  (é is not ASCII)
Error:  "Error: non-ASCII character 'é' at position 3"
Status: ✗ Conversion failed
```

**Solution**: Use ASCII equivalent:
```
Input:  "Cafe"
Output: 01000011 01100001 01100110 01100101
```

---

### Error: Invalid Binary Length

```
Input:  "1001 101"  (only 7 bits in last token)
Error:  "Error: binary token must be 8 bits, got 3 bits at position 2"
Status: ✗ Conversion failed
```

**Solution**: Ensure all tokens are exactly 8 bits:
```
Input:  "01001000 01000101"
Output: "HE"
```

---

### Error: Invalid Binary Characters

```
Input:  "01001002"  (contains '2', only 0 and 1 allowed)
Error:  "Error: invalid character '2' in binary token at position 0"
Status: ✗ Conversion failed
```

**Solution**: Use only 0s and 1s:
```
Input:  "01001000"
Output: "H"
```

---

### Error: Out of ASCII Range

```
Input:  "11111111"  (255 in decimal, outside ASCII 0-127)
Error:  "Error: binary value 255 out of ASCII range (0-127) at position 0"
Status: ✗ Conversion failed
```

**Valid ASCII range**: 00000000 to 01111111 (0-127 decimal)

---

## Troubleshooting

### Issue: Window Won't Respond

**Cause**: Application is processing large input

**Solution**:
- Wait 5-10 seconds (processing should complete)
- On Windows, check if "Not Responding" appears
- If frozen, close and restart application

### Issue: Text Won't Paste

**Cause**: Clipboard empty or formatting issue

**Solution**:
1. Copy text again from source
2. Try Ctrl+V or right-click → Paste
3. If still fails, try pasting into Notepad first, then copy again

### Issue: Binary Result Looks Wrong

**Cause**: Possible encoding mismatch

**Verification**:
1. Convert "A" to binary (should be 01000001)
2. If different, check:
   - Is Python version 3.7+?
   - Are you using standard ASCII?
   - Try "Hi" (should be 01001000 01101001)

### Issue: Can't See All Text (Overflow)

**Solution**:
1. Resize window bigger (drag edges)
2. Or scroll using arrow keys
3. The window supports scrollbars automatically

### Issue: Application Menu Not Working

**Solution**:
1. Click "Help" in the menu bar
2. Try "About" to verify GUI is responsive
3. If menu frozen, restart application

---

## FAQ

### Q: What's the maximum input size?
**A**: Limited only by available RAM (~1-10 million characters typical). For practical use, inputs under 100 KB work instantly.

### Q: Can I convert Unicode characters?
**A**: No. Only standard ASCII (0-127) is supported. Unicode requires different handling.

### Q: Does the app save my conversions?
**A**: No. All data is temporary and cleared when you close the window. This is intentional for privacy.

### Q: Can I export results to a file?
**A**: Manually: Copy result → Paste into text editor → Save. Future versions may add export buttons.

### Q: How accurate are the conversions?
**A**: 100% accurate. The algorithm is mathematically guaranteed. Every conversion can be verified by reverse-converting.

### Q: Why always 8 bits?
**A**: Standard ASCII uses 8 bits (1 byte) per character. This is universal for modern computing.

### Q: Can I run this on a Chromebook or tablet?
**A**: Not directly. Would need:
- Chromebook: Use Linux container + Python
- iPad/Android: Use a Python interpreter app or web version (if created)

### Q: Is this secure?
**A**: Yes. Application runs offline, no internet, no data storage. Binary conversions don't involve encryption.

### Q: Can I use this for encryption?
**A**: No. This is format conversion, not encryption. Binary representation of text is not secure.

### Q: How do I contribute?
**A**: See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Q: What encoding does it use?
**A**: Standard ASCII encoding (ISO 8859-1 for positions 0-127).

### Q: Can I modify the source code?
**A**: Yes! Licensed under MIT. See [LICENSE](LICENSE) for details.

---

## Tips & Tricks

### Tip 1: Verify Conversions

Always reverse-convert important data:
```
Text → Binary → (back) → Text
```

If the final text matches the original, everything is correct.

---

### Tip 2: Binary Patterns

Look for patterns in binary:
- All 0s = NULL character (00000000)
- All 1s = DEL character (01111111)
- Common letters start with 01: A=01000001, B=01000010, etc.

---

### Tip 3: Quick Reference

Keep handy conversions memorized:
- Space = 00100000
- 'A' = 01000001
- '0' = 00110000
- Newline = 00001010

---

### Tip 4: Batch Processing

Convert multiple items by:
1. Entering first item
2. Converting
3. Copying result somewhere
4. Clearing and repeating

---

### Tip 5: Learning Tool

Great for:
- Learning binary representation
- Understanding ASCII codes
- Teaching computer fundamentals
- Creating binary puzzles

---

## Next Steps

- Read [INSTALLATION.md](INSTALLATION.md) for setup help
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production use
- See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute changes

---

[⬆ Back to README](README.md)
