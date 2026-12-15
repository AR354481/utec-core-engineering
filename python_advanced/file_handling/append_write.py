#!/usr/bin/env python3
"""Module that defines a function to append text to a file."""


def append_write(filename="", text=""):
    """Append a string to a UTF-8 text file and return the characters added."""
    with open(filename, "a", encoding="utf-8") as f:
        return f.write(text)
