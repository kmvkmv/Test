#!/usr/bin/env python3
"""
Convert one or more JPG images to a single PDF file.

Usage:
    python3 jpg_to_pdf.py image1.jpg image2.jpg ... -o output.pdf
    python3 jpg_to_pdf.py *.jpg                          # outputs output.pdf
    python3 jpg_to_pdf.py /path/to/images/ -o result.pdf # all JPGs in a folder
"""

import argparse
import sys
from pathlib import Path
import img2pdf


def collect_jpgs(sources: list[str]) -> list[Path]:
    """Collect and sort JPG file paths from files or directories."""
    files: list[Path] = []
    for src in sources:
        p = Path(src)
        if p.is_dir():
            found = sorted(p.glob("*.jpg")) + sorted(p.glob("*.jpeg"))
            found += sorted(p.glob("*.JPG")) + sorted(p.glob("*.JPEG"))
            files.extend(found)
        elif p.is_file():
            files.append(p)
        else:
            print(f"Warning: '{src}' not found, skipping.", file=sys.stderr)
    return files


def jpg_to_pdf(sources: list[str], output: str) -> None:
    files = collect_jpgs(sources)
    if not files:
        print("Error: no JPG files found.", file=sys.stderr)
        sys.exit(1)

    print(f"Converting {len(files)} file(s) to '{output}':")
    for f in files:
        print(f"  {f}")

    with open(output, "wb") as out:
        out.write(img2pdf.convert([str(f) for f in files]))

    print(f"Done. PDF saved to '{output}'.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert JPG images to PDF.")
    parser.add_argument(
        "sources",
        nargs="+",
        help="JPG file(s) or directory containing JPG files.",
    )
    parser.add_argument(
        "-o", "--output",
        default="output.pdf",
        help="Output PDF file path (default: output.pdf).",
    )
    args = parser.parse_args()
    jpg_to_pdf(args.sources, args.output)


if __name__ == "__main__":
    main()
