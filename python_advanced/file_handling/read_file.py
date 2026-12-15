#!/usr/bin/env python3
"""Module that defines a function to read a text file."""


def read_file(filename=""):
    """Print the content of a UTF-8 text file to stdout."""
    with open(filename, encoding="utf-8") as f:
        print(f.read(), end="")
