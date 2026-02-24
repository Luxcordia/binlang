"""
main.py — Binlang v1.5  •  ASCII <-> Binary Converter
=======================================================
A lightweight, fully offline desktop tool for converting ASCII text to 8-bit
binary and back.  Runs entirely on the Python standard library; zero external
dependencies.

Encoding policy
---------------
  ASCII -> binary : Standard ASCII only (code points 0–127).
                    Any character outside that range stops conversion
                    immediately and reports the offending character.
  Binary -> ASCII : Accepts 8-bit tokens ('0'/'1' only) separated by any
                    whitespace.  The first invalid token stops conversion and
                    is reported clearly — no guessing or silent repair.

Output format
-------------
  Binary : 8-bit bytes joined by a single space, e.g. "01001000 01101001".
           No trailing spaces.  Order of input characters is preserved exactly.

Privacy guarantee
-----------------
  All processing is done in-memory on this machine only.
  No network access of any kind.  No telemetry.  No files written to disk.
  No data leaves the user's machine at any point.

Keyboard shortcuts (v1.5)
--------------------------
  Ctrl+Enter         Convert ASCII → Binary
  Ctrl+Shift+Enter   Convert Binary → ASCII
  Ctrl+L             Clear both panes
  Ctrl+D             Toggle dark / light theme
"""

import tkinter as tk
from tkinter import messagebox
from typing import Optional

APP_TITLE    = "Binlang"
APP_SUBTITLE = "ASCII \u2194 Binary Converter"
APP_VERSION  = "1.5.0"

# ---------------------------------------------------------------------------
# Conversion logic — pure functions, no GUI dependencies
#
# These functions are intentionally kept separate from the GUI so they can be
# imported and unit-tested independently (see tests/test_converter.py).
# ---------------------------------------------------------------------------

def ascii_to_binary(text: str) -> str:
    """Convert an ASCII string to a space-separated string of 8-bit binary bytes.

    Only code points 0–127 (standard ASCII) are accepted.
    Raises ValueError for any character outside that range.

    Args:
        text: Input string to encode.

    Returns:
        Space-separated 8-bit binary tokens, one per character.
        Returns an empty string when *text* is empty.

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
                "Only characters with code points 0–127 are supported."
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
      - The decoded code point must be in the range 0–127.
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
    tokens = [t for t in binary_text.split() if t]   # drop empty/whitespace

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
                "which is outside the ASCII range (0–127)."
            )
        chars.append(chr(code))

    return "".join(chars)


# ---------------------------------------------------------------------------
# Theme definitions
# ---------------------------------------------------------------------------

THEMES = {
    "light": {
        # Structural
        "bg":            "#F0F2F5",
        "panel_bg":      "#FFFFFF",
        "text_bg":       "#FFFFFF",
        "text_fg":       "#1A1A2E",
        "text_cursor":   "#1A1A2E",
        "text_sel_bg":   "#BFDBFE",
        "text_sel_fg":   "#1A1A2E",
        # Labels
        "header_bg":     "#1E3A5F",
        "header_fg":     "#FFFFFF",
        "pane_label_bg": "#E2E8F0",
        "pane_label_fg": "#374151",
        "separator":     "#CBD5E1",
        # Buttons
        "btn_binary_bg": "#2563EB",   # blue  – to binary
        "btn_binary_fg": "#FFFFFF",
        "btn_binary_ab": "#1D4ED8",   # active (hover)
        "btn_ascii_bg":  "#059669",   # emerald – to ascii
        "btn_ascii_fg":  "#FFFFFF",
        "btn_ascii_ab":  "#047857",
        "btn_clear_bg":  "#6B7280",   # slate
        "btn_clear_fg":  "#FFFFFF",
        "btn_clear_ab":  "#4B5563",
        "btn_theme_bg":  "#E2E8F0",
        "btn_theme_fg":  "#374151",
        "btn_theme_ab":  "#CBD5E1",
        # Status bar
        "status_bg":     "#E2E8F0",
        "status_ok":     "#166534",
        "status_err":    "#991B1B",
        "status_idle":   "#4B5563",
    },
    "dark": {
        # Structural
        "bg":            "#1E1E2E",
        "panel_bg":      "#2A2A3E",
        "text_bg":       "#1A1A2C",
        "text_fg":       "#CDD6F4",
        "text_cursor":   "#CDD6F4",
        "text_sel_bg":   "#3D5A80",
        "text_sel_fg":   "#CDD6F4",
        # Labels
        "header_bg":     "#11111B",
        "header_fg":     "#CDD6F4",
        "pane_label_bg": "#313244",
        "pane_label_fg": "#A6ADC8",
        "separator":     "#45475A",
        # Buttons
        "btn_binary_bg": "#89B4FA",   # blue
        "btn_binary_fg": "#1E1E2E",
        "btn_binary_ab": "#7AA2F7",
        "btn_ascii_bg":  "#A6E3A1",   # green
        "btn_ascii_fg":  "#1E1E2E",
        "btn_ascii_ab":  "#94D3A8",
        "btn_clear_bg":  "#585B70",   # overlay
        "btn_clear_fg":  "#CDD6F4",
        "btn_clear_ab":  "#6C7086",
        "btn_theme_bg":  "#313244",
        "btn_theme_fg":  "#CDD6F4",
        "btn_theme_ab":  "#45475A",
        # Status bar
        "status_bg":     "#181825",
        "status_ok":     "#A6E3A1",
        "status_err":    "#F38BA8",
        "status_idle":   "#A6ADC8",
    },
}

_MONO_FONT  = ("Consolas", "Menlo", "DejaVu Sans Mono", "Courier New", "Courier")
_UI_FONT    = ("Segoe UI", "Helvetica Neue", "Helvetica", "Arial", "TkDefaultFont")


def _best_font(candidates: tuple, size: int, weight: str = "normal") -> tuple:
    """Return the first available font from *candidates* as a (name, size, weight) tuple."""
    import tkinter.font as tkfont
    try:
        available = set(tkfont.families())
    except Exception:
        available = set()
    for name in candidates:
        if name in available:
            return (name, size, weight)
    return (candidates[-1], size, weight)


# ---------------------------------------------------------------------------
# GUI
# ---------------------------------------------------------------------------

class ConverterApp:
    """Binlang v1.5 main application window.

    Layout (top to bottom):
        [Header bar: title + theme toggle]
        [ASCII pane label]
        [ASCII text area + scrollbar]
        [Toolbar: To Binary | To ASCII | Clear]
        [Binary pane label]
        [Binary text area + scrollbar]
        [Status bar]
    """

    _PAD = 10

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self._theme_name = "light"
        self._widgets: list = []   # tracked for theme reapplication

        self.root.title(f"{APP_TITLE} {APP_VERSION}  \u2014  {APP_SUBTITLE}")
        self.root.geometry("700x640")
        self.root.minsize(520, 480)
        self.root.resizable(True, True)

        self._build_menu()
        self._build_layout()
        self._bind_shortcuts()
        self._apply_theme()

    # ------------------------------------------------------------------
    # Menu
    # ------------------------------------------------------------------

    def _build_menu(self) -> None:
        menubar = tk.Menu(self.root, tearoff=False)

        view_menu = tk.Menu(menubar, tearoff=False)
        view_menu.add_command(
            label="Toggle Dark / Light Mode\tCtrl+D",
            command=self._toggle_theme,
        )
        menubar.add_cascade(label="View", menu=view_menu)

        help_menu = tk.Menu(menubar, tearoff=False)
        help_menu.add_command(label="About\u2026", command=self._on_about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    # ------------------------------------------------------------------
    # Layout
    # ------------------------------------------------------------------

    def _build_layout(self) -> None:
        p = self._PAD

        self.root.columnconfigure(0, weight=1)
        # Rows 2 (ASCII area) and 5 (Binary area) expand vertically.
        self.root.rowconfigure(2, weight=1)
        self.root.rowconfigure(5, weight=1)

        # ── Row 0: Header bar ────────────────────────────────────────────
        self._header = tk.Frame(self.root, height=44)
        self._header.grid(row=0, column=0, sticky="ew")
        self._header.columnconfigure(0, weight=1)
        self._header.grid_propagate(False)

        self._header_title = tk.Label(
            self._header,
            text=f"{APP_TITLE}  v{APP_VERSION}",
        )
        self._header_title.grid(row=0, column=0, sticky="w", padx=(p + 4, 0), pady=8)

        self._header_sub = tk.Label(
            self._header,
            text=APP_SUBTITLE,
        )
        self._header_sub.grid(row=0, column=1, sticky="w", padx=(0, p))

        self._btn_theme = tk.Button(
            self._header,
            text="\u2600  Light",        # ☀ Light  (changes when toggled)
            relief="flat",
            cursor="hand2",
            command=self._toggle_theme,
            padx=8, pady=4,
            bd=0,
        )
        self._btn_theme.grid(row=0, column=2, sticky="e", padx=p, pady=6)

        # ── Row 1: ASCII pane label ───────────────────────────────────────
        self._ascii_label_bar = tk.Frame(self.root)
        self._ascii_label_bar.grid(row=1, column=0, sticky="ew", padx=p, pady=(p, 0))
        self._ascii_label = tk.Label(
            self._ascii_label_bar,
            text="  ASCII Text",
            anchor="w",
            pady=3,
        )
        self._ascii_label.pack(fill="x")

        # ── Row 2: ASCII text area ────────────────────────────────────────
        self.ascii_text = self._make_text_area(row=2)

        # ── Row 3: Toolbar ────────────────────────────────────────────────
        self._toolbar = tk.Frame(self.root)
        self._toolbar.grid(row=3, column=0, pady=(p - 2, p - 2))

        self._btn_to_binary = tk.Button(
            self._toolbar,
            text="\u25bc  To Binary    Ctrl+\u23ce",
            relief="flat",
            cursor="hand2",
            command=self._on_to_binary,
            padx=14, pady=7,
            bd=0,
        )
        self._btn_to_binary.pack(side="left", padx=(0, 6))
        _add_hover(self._btn_to_binary, "btn_binary_bg", "btn_binary_ab", self)

        self._btn_to_ascii = tk.Button(
            self._toolbar,
            text="\u25b2  To Text    Ctrl+\u21e7+\u23ce",
            relief="flat",
            cursor="hand2",
            command=self._on_to_ascii,
            padx=14, pady=7,
            bd=0,
        )
        self._btn_to_ascii.pack(side="left", padx=(0, 6))
        _add_hover(self._btn_to_ascii, "btn_ascii_bg", "btn_ascii_ab", self)

        self._btn_clear = tk.Button(
            self._toolbar,
            text="Clear    Ctrl+L",
            relief="flat",
            cursor="hand2",
            command=self._on_clear,
            padx=14, pady=7,
            bd=0,
        )
        self._btn_clear.pack(side="left")
        _add_hover(self._btn_clear, "btn_clear_bg", "btn_clear_ab", self)

        # ── Row 4: Binary pane label ──────────────────────────────────────
        self._binary_label_bar = tk.Frame(self.root)
        self._binary_label_bar.grid(row=4, column=0, sticky="ew", padx=p, pady=(0, 0))
        self._binary_label = tk.Label(
            self._binary_label_bar,
            text="  Binary",
            anchor="w",
            pady=3,
        )
        self._binary_label.pack(fill="x")

        # ── Row 5: Binary text area ───────────────────────────────────────
        self.binary_text = self._make_text_area(row=5)

        # ── Row 6: Status bar ─────────────────────────────────────────────
        self._status_var = tk.StringVar(value="\u25cf  Ready.")
        self._status_bar = tk.Frame(self.root)
        self._status_bar.grid(row=6, column=0, sticky="ew", pady=(p - 4, 0))
        self._status_label = tk.Label(
            self._status_bar,
            textvariable=self._status_var,
            anchor="w",
            padx=p,
            pady=4,
        )
        self._status_label.pack(fill="x")

    def _make_text_area(self, row: int) -> tk.Text:
        """Return a scrollable Text widget placed at the given root grid row."""
        p = self._PAD

        container = tk.Frame(self.root, bd=1, relief="flat")
        container.grid(row=row, column=0, sticky="nsew", padx=p, pady=(0, 0))
        container.columnconfigure(0, weight=1)
        container.rowconfigure(0, weight=1)

        font = _best_font(_MONO_FONT, 10)

        text = tk.Text(
            container,
            height=8,
            wrap="word",
            undo=True,
            font=font,
            padx=8,
            pady=6,
            relief="flat",
            bd=0,
        )
        text.grid(row=0, column=0, sticky="nsew")

        scrollbar = tk.Scrollbar(container, orient="vertical", command=text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        text["yscrollcommand"] = scrollbar.set

        # Tag for flash feedback
        text.tag_configure("flash")

        self._widgets.append(("text_area", text, container, scrollbar))
        return text

    # ------------------------------------------------------------------
    # Keyboard shortcuts
    # ------------------------------------------------------------------

    def _bind_shortcuts(self) -> None:
        for widget in (self.ascii_text, self.binary_text):
            widget.bind("<Control-Return>",         self._key_to_binary)
            widget.bind("<Control-Shift-Return>",   self._key_to_ascii)
            widget.bind("<Control-l>",              self._key_clear)
            widget.bind("<Control-L>",              self._key_clear)
            widget.bind("<Control-d>",              self._key_toggle_theme)
            widget.bind("<Control-D>",              self._key_toggle_theme)

    def _key_to_binary(self, event=None) -> str:
        self._on_to_binary()
        return "break"  # prevent default Ctrl+Enter behaviour in Text

    def _key_to_ascii(self, event=None) -> str:
        self._on_to_ascii()
        return "break"

    def _key_clear(self, event=None) -> str:
        self._on_clear()
        return "break"

    def _key_toggle_theme(self, event=None) -> str:
        self._toggle_theme()
        return "break"

    # ------------------------------------------------------------------
    # Theme
    # ------------------------------------------------------------------

    @property
    def _t(self) -> dict:
        return THEMES[self._theme_name]

    def _toggle_theme(self) -> None:
        self._theme_name = "dark" if self._theme_name == "light" else "light"
        self._apply_theme()

    def _apply_theme(self) -> None:
        t = self._t
        is_dark = self._theme_name == "dark"

        # Root window
        self.root.configure(bg=t["bg"])

        # Header
        self._header.configure(bg=t["header_bg"])
        self._header_title.configure(
            bg=t["header_bg"], fg=t["header_fg"],
            font=_best_font(_UI_FONT, 12, "bold"),
        )
        self._header_sub.configure(
            bg=t["header_bg"], fg=t["header_fg"],
            font=_best_font(_UI_FONT, 10),
        )

        moon_or_sun = "\U0001F319  Dark" if not is_dark else "\u2600  Light"
        self._btn_theme.configure(
            text=moon_or_sun,
            bg=t["btn_theme_bg"], fg=t["btn_theme_fg"],
            activebackground=t["btn_theme_ab"], activeforeground=t["btn_theme_fg"],
        )

        # Pane labels
        for bar, label in (
            (self._ascii_label_bar, self._ascii_label),
            (self._binary_label_bar, self._binary_label),
        ):
            bar.configure(bg=t["pane_label_bg"])
            label.configure(
                bg=t["pane_label_bg"], fg=t["pane_label_fg"],
                font=_best_font(_UI_FONT, 9, "bold"),
            )

        # Toolbar background and buttons
        self._toolbar.configure(bg=t["bg"])
        self._btn_to_binary.configure(
            bg=t["btn_binary_bg"], fg=t["btn_binary_fg"],
            activebackground=t["btn_binary_ab"], activeforeground=t["btn_binary_fg"],
            font=_best_font(_UI_FONT, 9, "bold"),
        )
        self._btn_to_ascii.configure(
            bg=t["btn_ascii_bg"], fg=t["btn_ascii_fg"],
            activebackground=t["btn_ascii_ab"], activeforeground=t["btn_ascii_fg"],
            font=_best_font(_UI_FONT, 9, "bold"),
        )
        self._btn_clear.configure(
            bg=t["btn_clear_bg"], fg=t["btn_clear_fg"],
            activebackground=t["btn_clear_ab"], activeforeground=t["btn_clear_fg"],
            font=_best_font(_UI_FONT, 9),
        )

        # Text areas
        for widget_info in self._widgets:
            if widget_info[0] == "text_area":
                _, text_widget, container, scrollbar = widget_info
                container.configure(bg=t["separator"], bd=1)
                text_widget.configure(
                    bg=t["text_bg"],
                    fg=t["text_fg"],
                    insertbackground=t["text_cursor"],
                    selectbackground=t["text_sel_bg"],
                    selectforeground=t["text_sel_fg"],
                )

        # Status bar
        self._status_bar.configure(bg=t["status_bg"])
        # Recolor the status label to match its current state
        current = self._status_var.get()
        if "\u25cf" in current:    # idle bullet
            fg = t["status_idle"]
        elif "\u2714" in current:  # check mark = success
            fg = t["status_ok"]
        else:                      # error
            fg = t["status_err"]
        self._status_label.configure(
            bg=t["status_bg"], fg=fg,
            font=_best_font(_UI_FONT, 9),
        )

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
            n = len(text)
            self._set_status(
                f"\u2714  Converted {n} character{'s' if n != 1 else ''} to binary.",
                ok=True,
            )
            self._flash_btn(self._btn_to_binary, "btn_binary_bg")
        except ValueError as exc:
            self._set_status(f"\u2718  {exc}", ok=False)

    def _on_to_ascii(self) -> None:
        binary = self.binary_text.get("1.0", "end-1c")
        if not binary.strip():
            self._set_status("No binary data to convert.", ok=False)
            return
        try:
            text = binary_to_ascii(binary)
            self._replace(self.ascii_text, text)
            n = len(text)
            self._set_status(
                f"\u2714  Decoded {n} byte{'s' if n != 1 else ''} to ASCII text.",
                ok=True,
            )
            self._flash_btn(self._btn_to_ascii, "btn_ascii_bg")
        except ValueError as exc:
            self._set_status(f"\u2718  {exc}", ok=False)

    def _on_clear(self) -> None:
        self._replace(self.ascii_text, "")
        self._replace(self.binary_text, "")
        self._set_status("\u25cf  Cleared.", ok=None)

    def _on_about(self) -> None:
        messagebox.showinfo(
            f"About {APP_TITLE}",
            f"{APP_TITLE}  v{APP_VERSION}\n"
            f"{APP_SUBTITLE}\n\n"
            "Encoding\n"
            "  ASCII \u2192 Binary :  8-bit bytes, space-separated.\n"
            "  Only standard ASCII (code points 0\u2013127).\n"
            "  Binary \u2192 ASCII :  strict 8-bit tokens, '0'/'1' only.\n"
            "  First invalid token stops conversion and is reported.\n\n"
            "Keyboard shortcuts\n"
            "  Ctrl+Enter          \u2192  Convert ASCII \u2192 Binary\n"
            "  Ctrl+Shift+Enter    \u2192  Convert Binary \u2192 ASCII\n"
            "  Ctrl+L              \u2192  Clear both panes\n"
            "  Ctrl+D              \u2192  Toggle dark / light theme\n\n"
            "Privacy\n"
            "  100\u202f\u0025 local \u2014 no network access whatsoever.\n"
            "  No telemetry, analytics, or background tasks.\n"
            "  All data stays in memory on your machine only.\n\n"
            f"License: MIT \u2022 \u00a9 Luxcordia",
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

    def _set_status(self, message: str, ok: Optional[bool] = True) -> None:
        """Update the status bar text with appropriate color."""
        self._status_var.set(message)
        t = self._t
        if ok is True:
            fg = t["status_ok"]
        elif ok is False:
            fg = t["status_err"]
        else:
            fg = t["status_idle"]
        self._status_label.configure(fg=fg)

    def _flash_btn(self, btn: tk.Button, base_key: str) -> None:
        """Briefly lighten a button to give visual confirmation of a conversion."""
        t = self._t
        original_bg = t[base_key]
        # Slightly blend toward white (light theme) or black (dark theme)
        btn.configure(bg=_blend_color(original_bg, "#FFFFFF", 0.4))
        self.root.after(160, lambda: btn.configure(bg=original_bg))


# ---------------------------------------------------------------------------
# Small utility functions
# ---------------------------------------------------------------------------

def _add_hover(btn: tk.Button, normal_key: str, active_key: str,
               app: "ConverterApp") -> None:
    """Bind Enter/Leave events to simulate hover color change."""
    def on_enter(_event):
        btn.configure(bg=app._t[active_key])

    def on_leave(_event):
        btn.configure(bg=app._t[normal_key])

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)


def _blend_color(hex1: str, hex2: str, ratio: float) -> str:
    """Return a hex color that is *ratio* of the way from *hex1* to *hex2*."""
    r1, g1, b1 = int(hex1[1:3], 16), int(hex1[3:5], 16), int(hex1[5:7], 16)
    r2, g2, b2 = int(hex2[1:3], 16), int(hex2[3:5], 16), int(hex2[5:7], 16)
    r = int(r1 + (r2 - r1) * ratio)
    g = int(g1 + (g2 - g1) * ratio)
    b = int(b1 + (b2 - b1) * ratio)
    return f"#{r:02X}{g:02X}{b:02X}"


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
