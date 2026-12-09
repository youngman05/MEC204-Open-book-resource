"""Rebuild the paired booklet using its original input order and page layout."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import fitz

from add_pdf_page_numbers import add_page_numbers
from make_pdf_4up import make_4up


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    spec = json.loads((root / "slides" / "booklet.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True, help="Directory of the 12 original topic PDFs.")
    parser.add_argument("--output", type=Path, default=root / spec["output_filename"])
    args = parser.parse_args()

    inputs = []
    for entry in spec["inputs"]:
        path = args.input_dir / entry["source_filename"]
        if not path.is_file():
            parser.error(f"Missing source PDF: {path}")
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != entry["source_sha256"]:
            parser.error(f"Source PDF differs from the paired edition: {path.name}")
        with fitz.open(path) as doc:
            if len(doc) != entry["source_pages"]:
                parser.error(f"Unexpected source page count: {path.name}")
        inputs.append(path)

    build = root / "build"
    build.mkdir(exist_ok=True)
    unnumbered = build / "slides-unnumbered.pdf"
    output = args.output.resolve()
    if output == unnumbered.resolve():
        parser.error("Output must differ from the intermediate unnumbered PDF.")
    make_4up(inputs, unnumbered, **spec["layout"])
    add_page_numbers(unnumbered, output, **spec["page_numbers"])
    with fitz.open(output) as doc:
        if len(doc) != spec["pdf_pages"]:
            raise RuntimeError(f"Unexpected booklet page count: {len(doc)}")
    print(f"Created {output} ({spec['pdf_pages']} pages, {spec['source_slide_pages']} slides).")


if __name__ == "__main__":
    main()
