from __future__ import annotations

import argparse
import math
from pathlib import Path

import fitz


A4_LANDSCAPE = fitz.Rect(0, 0, 841.8898, 595.2756)
FONT = "helv"


def fit_rect(source: fitz.Rect, target: fitz.Rect) -> fitz.Rect:
    scale = min(target.width / source.width, target.height / source.height)
    width = source.width * scale
    height = source.height * scale
    x0 = target.x0 + (target.width - width) / 2
    y0 = target.y0 + (target.height - height) / 2
    return fitz.Rect(x0, y0, x0 + width, y0 + height)


def draw_title_page(out: fitz.Document, title: str) -> None:
    page = out.new_page(width=A4_LANDSCAPE.width, height=A4_LANDSCAPE.height)
    page.insert_textbox(
        fitz.Rect(48, 210, A4_LANDSCAPE.width - 48, 300),
        title,
        fontname=FONT,
        fontsize=30,
        align=fitz.TEXT_ALIGN_CENTER,
    )


def draw_toc_page(out: fitz.Document, entries: list[tuple[str, int]]) -> None:
    page = out.new_page(width=A4_LANDSCAPE.width, height=A4_LANDSCAPE.height)
    page.insert_textbox(
        fitz.Rect(48, 36, A4_LANDSCAPE.width - 48, 74),
        "Lecture Slides 4-up Print Contents",
        fontname=FONT,
        fontsize=22,
        align=fitz.TEXT_ALIGN_CENTER,
    )
    y = 105
    row_h = 24
    x_title = 96
    x_page = A4_LANDSCAPE.width - 145
    page.insert_text((x_title, y), "Topic", fontname=FONT, fontsize=13)
    page.insert_text((x_page, y), "Start page", fontname=FONT, fontsize=13)
    y += 12
    page.draw_line((x_title, y), (A4_LANDSCAPE.width - 96, y), color=(0.2, 0.2, 0.2), width=0.7)
    y += row_h
    for title, page_number in entries:
        if y > A4_LANDSCAPE.height - 58:
            page = out.new_page(width=A4_LANDSCAPE.width, height=A4_LANDSCAPE.height)
            y = 58
        page.insert_text((x_title, y), title, fontname=FONT, fontsize=12)
        page.insert_text((x_page, y), str(page_number), fontname=FONT, fontsize=12)
        y += row_h


def sheet_count(input_pdf: Path) -> int:
    with fitz.open(input_pdf) as src:
        return math.ceil(src.page_count / 4)


def calculate_toc_entries(input_pdfs: list[Path], toc_pages: int, title_pages: bool) -> list[tuple[str, int]]:
    entries: list[tuple[str, int]] = []
    current_page = toc_pages + 1
    for input_pdf in input_pdfs:
        start_page = current_page
        entries.append((input_pdf.stem, start_page))
        current_page += sheet_count(input_pdf)
        if title_pages:
            current_page += 1
    return entries


def content_rect_for_page(
    page_number: int,
    outer_margin: float,
    inner_margin: float,
    top_margin: float,
    bottom_margin: float,
    gutter: float,
) -> fitz.Rect:
    if page_number % 2 == 1:
        left = inner_margin
        right = outer_margin
    else:
        left = outer_margin
        right = inner_margin
    return fitz.Rect(
        A4_LANDSCAPE.x0 + left,
        A4_LANDSCAPE.y0 + top_margin,
        A4_LANDSCAPE.x1 - right,
        A4_LANDSCAPE.y1 - bottom_margin,
    )


def add_4up_pages(
    out: fitz.Document,
    input_pdf: Path,
    outer_margin: float,
    inner_margin: float,
    top_margin: float,
    bottom_margin: float,
    gutter: float,
    title_pages: bool,
) -> None:
    src = fitz.open(input_pdf)
    if title_pages:
        draw_title_page(out, input_pdf.stem)

    for sheet_index in range(math.ceil(src.page_count / 4)):
        page = out.new_page(width=A4_LANDSCAPE.width, height=A4_LANDSCAPE.height)
        page_number = out.page_count
        usable = content_rect_for_page(
            page_number,
            outer_margin=outer_margin,
            inner_margin=inner_margin,
            top_margin=top_margin,
            bottom_margin=bottom_margin,
            gutter=gutter,
        )
        cell_w = (usable.width - gutter) / 2
        cell_h = (usable.height - gutter) / 2

        cells = [
            fitz.Rect(usable.x0, usable.y0, usable.x0 + cell_w, usable.y0 + cell_h),
            fitz.Rect(usable.x0 + cell_w + gutter, usable.y0, usable.x1, usable.y0 + cell_h),
            fitz.Rect(usable.x0, usable.y0 + cell_h + gutter, usable.x0 + cell_w, usable.y1),
            fitz.Rect(usable.x0 + cell_w + gutter, usable.y0 + cell_h + gutter, usable.x1, usable.y1),
        ]

        for slot in range(4):
            src_index = sheet_index * 4 + slot
            if src_index >= src.page_count:
                break
            src_page = src[src_index]
            target = fit_rect(src_page.rect, cells[slot])
            page.show_pdf_page(target, src, src_index, keep_proportion=True)

    src.close()


def make_4up(
    input_pdfs: list[Path],
    output_pdf: Path,
    outer_margin: float,
    inner_margin: float,
    top_margin: float,
    bottom_margin: float,
    gutter: float,
    title_pages: bool,
    toc: bool,
) -> None:
    out = fitz.open()
    if toc:
        entries = calculate_toc_entries(input_pdfs, toc_pages=1, title_pages=title_pages)
        draw_toc_page(out, entries)
    for input_pdf in input_pdfs:
        add_4up_pages(out, input_pdf, outer_margin, inner_margin, top_margin, bottom_margin, gutter, title_pages)

    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    out.save(output_pdf, garbage=4, deflate=True)
    out.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a landscape A4 4-up PDF from slide PDFs.")
    parser.add_argument("input_pdf", type=Path, nargs="+")
    parser.add_argument("output_pdf", type=Path)
    parser.add_argument("--margin", type=float, default=None, help="Compatibility alias: set all margins in pt.")
    parser.add_argument("--outer-margin", type=float, default=8.0, help="Fore-edge margin in pt.")
    parser.add_argument("--inner-margin", type=float, default=42.0, help="Binding-side margin in pt.")
    parser.add_argument("--top-bottom-margin", type=float, default=8.0, help="Top/bottom margin in pt.")
    parser.add_argument("--top-margin", type=float, default=None, help="Top margin in pt. Overrides --top-bottom-margin.")
    parser.add_argument("--bottom-margin", type=float, default=None, help="Bottom margin in pt. Overrides --top-bottom-margin.")
    parser.add_argument("--gutter", type=float, default=8.0, help="Gap between slide cells in pt.")
    parser.add_argument("--title-pages", action="store_true", help="Insert a simple title page before each input PDF.")
    parser.add_argument("--toc", action="store_true", help="Insert a table of contents page at the front.")
    args = parser.parse_args()

    outer_margin = args.margin if args.margin is not None else args.outer_margin
    inner_margin = args.margin if args.margin is not None else args.inner_margin
    top_bottom_margin = args.margin if args.margin is not None else args.top_bottom_margin
    top_margin = top_bottom_margin if args.top_margin is None else args.top_margin
    bottom_margin = top_bottom_margin if args.bottom_margin is None else args.bottom_margin

    make_4up(
        args.input_pdf,
        args.output_pdf,
        outer_margin,
        inner_margin,
        top_margin,
        bottom_margin,
        args.gutter,
        args.title_pages,
        args.toc,
    )


if __name__ == "__main__":
    main()
