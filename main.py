"""
main.py — ASCII <-> Binary Converter
=====================================
A minimal, fully offline desktop tool for converting ASCII text to 8-bit
binary and back.

Encoding policy
---------------
  ASCII -> binary : Standard ASCII only (code points 0-127).
                    Any character outside that range stops conversion
                    immediately and reports the offending character.
  Binary -> ASCII : Accepts 8-bit tokens ('0'/'1' only) separated by any
                    whitespace. The first invalid token stops conversion and
                    is reported clearly — no guessing or silent repair.

Output format
-------------
  Binary : 8-bit bytes joined by a single space, e.g. "01001000 01101001".
           No trailing spaces. Order of input characters is preserved exactly.

Privacy guarantee
-----------------
  All processing is done in-memory on this machine only.
  No network access of any kind. No telemetry. No files written.
  No data leaves the user's machine at any point.
"""

import tkinter as tk
from tkinter import messagebox

APP_TITLE = "ASCII <-> Binary Converter"
APP_VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# Conversion logic — pure functions, no GUI dependencies
#
# These functions are intentionally kept separate from the GUI so they can be
# imported and unit-tested independently (see tests/test_converter.py).
# ---------------------------------------------------------------------------

def ascii_to_binary(text: str) -> str:
    """Convert an ASCII string to a space-separated string of 8-bit binary bytes.

    Only code points 0-127 (standard ASCII) are accepted.
    Raises ValueError for any character outside that range.

    Args:
        text: Input string to encode.

    Returns:
        Space-separated 8-bit binary tokens, one per character.
        Returns an empty string when text is empty.

    Examples:
        >>> ascii_to_binary("Hi")
        '01001000 01101001'
        >>> ascii_to_binary("A ")
        '01000001 00100000'
    """
    parts = []
    for i, ch in enumerate(text):
        code = ord(ch)
        if code > 127:
            raise ValueError(
                f"Character {ch!r} at position {i + 1} "
                f"(Unicode code point U+{code:04X}) is not standard ASCII. "
                "Only characters with code points 0-127 are supported."
            )
        parts.append(format(code, "08b"))
    return " ".join(parts)


def binary_to_ascii(binary_text: str) -> str:
    """Convert a whitespace-separated string of 8-bit binary tokens to ASCII text.

    Input tokens may be separated by spaces, tabs, or newlines; empty tokens
    (produced by consecutive whitespace) are silently ignored.

    Validation rules (strict — no silent repair):
      - Each non-empty token must be exactly 8 characters long.
      - Each character in a token must be '0' or '1'.
      - The decoded code point must be in the range 0-127.
    The first token that fails any rule stops conversion immediately.

    Args:
        binary_text: Whitespace-separated 8-bit binary string.

    Returns:
        Decoded ASCII string.

    Raises:
        ValueError: On empty input or the first invalid token, with a
                    human-readable description of the problem.

    Examples:
        >>> binary_to_ascii("01001000 01101001")
        'Hi'
        >>> binary_to_ascii("01000001  00100000")   # extra space is fine
        'A '
    """
    tokens = [t for t in binary_text.split() if t]  # drop empty/whitespace tokens

    if not tokens:
        raise ValueError("Input is empty. Enter binary data to convert.")

    chars = []
    for i, token in enumerate(tokens, start=1):
        # Rule 1: length must be exactly 8
        if len(token) != 8:
            raise ValueError(
                f"Token {i} ({token!r}) has {len(token)} bit(s); "
                "expected exactly 8."
            )
        # Rule 2: only '0' and '1' allowed
        bad_chars = sorted(set(c for c in token if c not in "01"))
        if bad_chars:
            raise ValueError(
                f"Token {i} ({token!r}) contains invalid character(s): "
                + ", ".join(repr(c) for c in bad_chars)
                + ". Only '0' and '1' are allowed."
            )
        # Rule 3: decoded value must be a valid ASCII code point
        code = int(token, 2)
        if code > 127:
            raise ValueError(
                f"Token {i} ({token!r}) decodes to code point {code}, "
                "which is outside the ASCII range (0-127)."
            )
        chars.append(chr(code))

    return "".join(chars)


# ---------------------------------------------------------------------------
# GUI
# ---------------------------------------------------------------------------

class ConverterApp:
    """Main application window.

    Layout (top to bottom):
        [ASCII Text label]
        [ASCII text area + scrollbar]
        [Convert to Binary | Convert to Text | Clear]
        [Binary label]
        [Binary text area + scrollbar]
        [status bar]
    """

    _PAD = 8  # default padding (pixels)

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("640x560")
        self.root.minsize(480, 420)
        self.root.resizable(True, True)

        self._build_menu()
        self._build_layout()

    # ------------------------------------------------------------------
    # Menu
    # ------------------------------------------------------------------

    def _build_menu(self) -> None:
        menubar = tk.Menu(self.root)
        help_menu = tk.Menu(menubar, tearoff=False)
        help_menu.add_command(label="About", command=self._on_about)
        menubar.add_cascade(label="Help", menu=help_menu)
        self.root.config(menu=menubar)

    # ------------------------------------------------------------------
    # Layout
    # ------------------------------------------------------------------

    def _build_layout(self) -> None:
        p = self._PAD

        # The root window uses a single expanding column.
        # Rows 1 and 4 (the text areas) expand vertically.
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        self.root.rowconfigure(4, weight=1)

        # ASCII label
        tk.Label(self.root, text="ASCII Text", anchor="w").grid(
            row=0, column=0, sticky="w", padx=p, pady=(p, 1)
        )

        # ASCII text area
        self.ascii_text = self._make_text_area(row=1)

        # Button row
        btn_frame = tk.Frame(self.root)
        btn_frame.grid(row=2, column=0, pady=p)

        tk.Button(
            btn_frame, text="Convert to Binary  v",
            width=22, command=self._on_to_binary,
        ).pack(side="left", padx=p)

        tk.Button(
            btn_frame, text="^  Convert to Text",
            width=22, command=self._on_to_ascii,
        ).pack(side="left", padx=p)

        tk.Button(
            btn_frame, text="Clear",
            width=10, command=self._on_clear,
        ).pack(side="left", padx=p)

        # Binary label
        tk.Label(self.root, text="Binary", anchor="w").grid(
            row=3, column=0, sticky="w", padx=p, pady=(0, 1)
        )

        # Binary text area
        self.binary_text = self._make_text_area(row=4)

        # Status bar — sunken relief gives a clear visual separation
        self._status_var = tk.StringVar(value="Ready.")
        self._status_label = tk.Label(
            self.root,
            textvariable=self._status_var,
            anchor="w",
            relief="sunken",
            bd=1,
            padx=4,
        )
        self._status_label.grid(row=5, column=0, sticky="ew", pady=(p, 0))

    def _make_text_area(self, row: int) -> tk.Text:
        """Return a scrollable Text widget placed at the given root grid row."""
        p = self._PAD

        # A container frame lets the Text + Scrollbar pair resize as a unit.
        container = tk.Frame(self.root)
        container.grid(row=row, column=0, sticky="nsew", padx=p)
        container.columnconfigure(0, weight=1)
        container.rowconfigure(0, weight=1)

        text = tk.Text(
            container,
            height=8,
            wrap="word",   # wrap at spaces between byte tokens — readable
            undo=True,     # Ctrl+Z / Ctrl+Y work out of the box
        )
        text.grid(row=0, column=0, sticky="nsew")

        scrollbar = tk.Scrollbar(container, orient="vertical", command=text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        text["yscrollcommand"] = scrollbar.set

        return text

    # ------------------------------------------------------------------
    # Button callbacks
    # ------------------------------------------------------------------

    def _on_to_binary(self) -> None:
        text = self.ascii_text.get("1.0", "end-1c")
        if not text:
            self._set_status("No ASCII text to convert.", ok=False)
            return
        try:
            binary = ascii_to_binary(text)
            self._replace(self.binary_text, binary)
            self._set_status(f"Converted {len(text)} character(s) to binary.")
        except ValueError as exc:
            self._set_status(str(exc), ok=False)

    def _on_to_ascii(self) -> None:
        binary = self.binary_text.get("1.0", "end-1c")
        if not binary.strip():
            self._set_status("No binary data to convert.", ok=False)
            return
        try:
            text = binary_to_ascii(binary)
            self._replace(self.ascii_text, text)
            self._set_status(f"Converted {len(text)} byte(s) to ASCII text.")
        except ValueError as exc:
            self._set_status(str(exc), ok=False)

    def _on_clear(self) -> None:
        self._replace(self.ascii_text, "")
        self._replace(self.binary_text, "")
        self._set_status("Cleared.")

    def _on_about(self) -> None:
        messagebox.showinfo(
            f"About {APP_TITLE}",
            f"{APP_TITLE}  v{APP_VERSION}\n\n"
            "Converts ASCII text <-> 8-bit binary, entirely offline.\n\n"
            "Encoding\n"
            "  ASCII -> binary : 8-bit bytes, space-separated.\n"
            "  Only standard ASCII (code points 0-127) is accepted.\n"
            "  Binary -> ASCII : strict 8-bit tokens, '0'/'1' only.\n"
            "  First invalid token stops conversion and is reported.\n\n"
            "Privacy\n"
            "  Runs 100% locally -- no network access whatsoever.\n"
            "  No telemetry, analytics, or background tasks.\n"
            "  All data stays in memory on your machine only.",
            parent=self.root,
        )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _replace(self, widget: tk.Text, content: str) -> None:
        """Overwrite the full content of a Text widget."""
        widget.delete("1.0", "end")
        if content:
            widget.insert("1.0", content)

    def _set_status(self, message: str, ok: bool = True) -> None:
        """Update the status bar text. Errors are shown in red."""
        self._status_var.set(message)
        self._status_label.config(fg="black" if ok else "red")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
