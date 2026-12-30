"""Render the figures in build/document.json after running extract.py."""
from pathlib import Path
import re

from config import BUILD, IMAGES, PDF
from pdf_figures import render_book


def is_text_only_svg(path):
    """True for PDF text that mutool exported as glyph-outline artwork."""
    with open(path) as fh:
        svg = fh.read()
    return 'data-text=' in svg and not re.search(r'<image\b', svg)


def main():
    render_book(PDF, Path(BUILD) / "document.json", IMAGES, right_edge=530.0,
                min_size=4, reject_svg=is_text_only_svg, skip_errors=True)


if __name__ == "__main__":
    main()
