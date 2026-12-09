from __future__ import annotations

import argparse
from pathlib import Path

import fitz


FONT = "helv"


def add_page_numbers(
    input_pdf: Path,
    output_pdf: Path,
    start: int,
    font_size: float,
    bottom_margin: float,
    color: tuple[float, float, float],
) -> None:
    doc = fitz.open(input_pdf)
    for index, page in enumerate(doc):
        number = str(start + index)
        text_width = fitz.get_text_length(number, fontname=FONT, fontsize=font_size)
        x = (page.rect.width - text_width) / 2
        y = page.rect.height - bottom_margin
        page.insert_text(
            (x, y),
            number,
            fontname=FONT,
            fontsize=font_size,
            color=color,
        )

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_pdf, garbage=4, deflate=True)
    doc.close()


def parse_color(value: str) -> tuple[float, float, float]:
    parts = [float(part.strip()) for part in value.split(",")]
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("Color must be three comma-separated numbers, e.g. 0,0,0.")
    if any(part < 0 or part > 1 for part in parts):
        raise argparse.ArgumentTypeError("Color values must be between 0 and 1.")
    return parts[0], parts[1], parts[2]


def main() -> None:
    parser = argparse.ArgumentParser(description="Add centered footer page numbers to a PDF.")
    parser.add_argument("input_pdf", type=Path)
    parser.add_argument("output_pdf", type=Path)
    parser.add_argument("--start", type=int, default=1, help="Page number shown on the first PDF page.")
    parser.add_argument("--font-size", type=float, default=10.0)
    parser.add_argument("--bottom-margin", type=float, default=12.0)
    parser.add_argument("--color", type=parse_color, default=(0.0, 0.0, 0.0))
    args = parser.parse_args()

    add_page_numbers(
        args.input_pdf,
        args.output_pdf,
        start=args.start,
        font_size=args.font_size,
        bottom_margin=args.bottom_margin,
        color=args.color,
    )


if __name__ == "__main__":
    main()
