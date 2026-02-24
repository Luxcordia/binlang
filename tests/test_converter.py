"""
tests/test_converter.py
=======================
Unit tests for the pure conversion functions in main.py.

Run from the project root:
    python -m pytest                   # all tests, concise output
    python -m pytest -v                # verbose (shows each test name)
    python -m pytest tests/test_converter.py  # this file only

No special test infrastructure is needed beyond pytest (or unittest).
The conversion functions carry no GUI dependencies, so they are safe to
import and call in isolation.
"""

import sys
import os

# Allow "import main" when pytest is run from the project root.
# pytest adds the current directory to sys.path automatically when using
# "python -m pytest", so this line is a safety net for direct invocation.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from main import ascii_to_binary, binary_to_ascii


# ===========================================================================
# ascii_to_binary
# ===========================================================================

class TestAsciiToBinary:

    def test_single_uppercase_letter(self):
        assert ascii_to_binary("A") == "01000001"

    def test_single_lowercase_letter(self):
        assert ascii_to_binary("a") == "01100001"

    def test_short_word(self):
        assert ascii_to_binary("Hi") == "01001000 01101001"

    def test_space_is_encoded(self):
        # Space is 0x20 = 32 decimal = 00100000 binary
        assert ascii_to_binary(" ") == "00100000"

    def test_space_between_words(self):
        result = ascii_to_binary("A B")
        tokens = result.split(" ")
        assert len(tokens) == 3
        assert tokens[1] == "00100000"  # the space character

    def test_newline_is_encoded(self):
        # '\n' is 0x0A = 10 decimal = 00001010 binary
        result = ascii_to_binary("\n")
        assert result == "00001010"

    def test_tab_is_encoded(self):
        # '\t' is 0x09 = 9 decimal = 00001001 binary
        assert ascii_to_binary("\t") == "00001001"

    def test_digits(self):
        # '0' = 48, '9' = 57
        assert ascii_to_binary("0") == "00110000"
        assert ascii_to_binary("9") == "00111001"

    def test_all_tokens_are_8_bits(self):
        result = ascii_to_binary("Hello, World!")
        for token in result.split(" "):
            assert len(token) == 8, f"Token {token!r} is not 8 bits"

    def test_all_tokens_contain_only_0_and_1(self):
        result = ascii_to_binary("Test 123\n\t!")
        for token in result.split(" "):
            assert set(token) <= {"0", "1"}, f"Token {token!r} has invalid chars"

    def test_empty_string_returns_empty(self):
        assert ascii_to_binary("") == ""

    def test_output_has_no_trailing_space(self):
        result = ascii_to_binary("abc")
        assert not result.endswith(" ")

    def test_output_token_count_matches_input_length(self):
        text = "Hello!"
        result = ascii_to_binary(text)
        assert len(result.split(" ")) == len(text)

    def test_null_character_is_encoded(self):
        # '\x00' = code point 0 = 00000000
        assert ascii_to_binary("\x00") == "00000000"

    def test_del_character_is_encoded(self):
        # '\x7f' = code point 127 = 01111111
        assert ascii_to_binary("\x7f") == "01111111"

    def test_non_ascii_raises_value_error(self):
        with pytest.raises(ValueError, match="not standard ASCII"):
            ascii_to_binary("café")

    def test_non_ascii_reports_position(self):
        # The non-ASCII char is at position 4 (1-indexed)
        with pytest.raises(ValueError, match="position 4"):
            ascii_to_binary("abc\u00e9")

    def test_emoji_raises_value_error(self):
        with pytest.raises(ValueError):
            ascii_to_binary("hi 🙂")

    def test_roundtrip_via_binary(self):
        # ascii_to_binary followed by binary_to_ascii must be the identity.
        original = "The quick brown fox!\n\t123"
        assert binary_to_ascii(ascii_to_binary(original)) == original


# ===========================================================================
# binary_to_ascii
# ===========================================================================

class TestBinaryToAscii:

    def test_single_byte(self):
        assert binary_to_ascii("01000001") == "A"

    def test_two_bytes(self):
        assert binary_to_ascii("01001000 01101001") == "Hi"

    def test_space_character_roundtrip(self):
        assert binary_to_ascii("00100000") == " "

    def test_multiple_spaces_between_tokens_are_ignored(self):
        # Extra whitespace between tokens must be tolerated.
        assert binary_to_ascii("01000001   01000010") == "AB"

    def test_newline_between_tokens_is_tolerated(self):
        assert binary_to_ascii("01000001\n01000010") == "AB"

    def test_tab_between_tokens_is_tolerated(self):
        assert binary_to_ascii("01000001\t01000010") == "AB"

    def test_leading_trailing_whitespace_is_ignored(self):
        assert binary_to_ascii("  01000001  ") == "A"

    def test_null_byte_token(self):
        assert binary_to_ascii("00000000") == "\x00"

    def test_del_byte_token(self):
        assert binary_to_ascii("01111111") == "\x7f"

    def test_empty_string_raises(self):
        with pytest.raises(ValueError, match="empty"):
            binary_to_ascii("")

    def test_whitespace_only_raises(self):
        with pytest.raises(ValueError, match="empty"):
            binary_to_ascii("   \t\n   ")

    def test_token_too_short_raises(self):
        with pytest.raises(ValueError, match="Token 1"):
            binary_to_ascii("0100000")  # 7 bits

    def test_token_too_long_raises(self):
        with pytest.raises(ValueError, match="Token 1"):
            binary_to_ascii("010000010")  # 9 bits

    def test_invalid_char_in_token_raises(self):
        with pytest.raises(ValueError, match="Token 1"):
            binary_to_ascii("0100A001")

    def test_invalid_char_reported_with_token_number(self):
        # First token is valid; second is bad — error must reference token 2.
        with pytest.raises(ValueError, match="Token 2"):
            binary_to_ascii("01000001 0100X001")

    def test_out_of_ascii_range_raises(self):
        # 11111111 = 255, outside 0-127
        with pytest.raises(ValueError, match="code point 255"):
            binary_to_ascii("11111111")

    def test_error_stops_at_first_bad_token(self):
        # Two bad tokens — the error must mention token 2 (the first bad one).
        with pytest.raises(ValueError, match="Token 2"):
            binary_to_ascii("01000001 BADINPUT 01000011")

    def test_roundtrip_all_printable_ascii(self):
        # All printable ASCII characters (32-126) must survive a round-trip.
        printable = "".join(chr(i) for i in range(32, 127))
        assert binary_to_ascii(ascii_to_binary(printable)) == printable

    def test_roundtrip_control_characters(self):
        # A selection of control characters (0-31, 127) must also round-trip.
        controls = "".join(chr(i) for i in [0, 9, 10, 13, 27, 127])
        assert binary_to_ascii(ascii_to_binary(controls)) == controls
