#!/usr/bin/env python3
"""Copy PDFs into English topic folders using reviewed paper metadata."""

from __future__ import annotations

import argparse
import csv
import re
import shutil
from pathlib import Path


UNSAFE = '\\/:*?"<>|'


def sanitize_segment(value: str) -> str:
    value = (value or "").strip()
    value = value.replace(":", "_")
    for char in UNSAFE:
        if char == ":":
            continue
        value = value.replace(char, "")
    normalized = "_".join(value.split())
    normalized = re.sub(r"_+", "_", normalized).strip("_")
    return normalized or "to_confirm"


def unique_target(path: Path) -> Path:
    if not path.exists():
        return path
    for index in range(2, 1000):
        candidate = path.with_name(f"{path.stem}-{index}{path.suffix}")
        if not candidate.exists():
            return candidate
    raise RuntimeError(f"Could not find available target filename: {path}")


def get_title(row: dict[str, str]) -> str:
    return row.get("complete_english_title") or row.get("english_title") or "title_to_confirm"


def get_author(row: dict[str, str]) -> str:
    return row.get("first_author") or "first_author_to_confirm"


def copy_from_manifest(manifest: Path, out_dir: Path, dry_run: bool) -> list[tuple[Path, Path]]:
    planned: list[tuple[Path, Path]] = []
    with manifest.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {
            "file_path",
            "year",
            "source",
            "english_topic_category",
            "english_content_note",
            "first_author",
        }
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"Manifest is missing required columns: {', '.join(sorted(missing))}")
        fields = set(reader.fieldnames or [])
        if not ({"complete_english_title", "english_title"} & fields):
            raise SystemExit("Manifest needs complete_english_title or english_title")
        if "first_author" not in fields:
            raise SystemExit("Manifest needs first_author")

        for row in reader:
            source_pdf = Path(row["file_path"]).resolve()
            if not source_pdf.is_file():
                raise SystemExit(f"Source PDF does not exist: {source_pdf}")
            filename = "{}-{}-{}-{}-{}.pdf".format(
                sanitize_segment(row["year"]),
                sanitize_segment(row["source"]),
                sanitize_segment(get_title(row)),
                sanitize_segment(row["english_content_note"]),
                sanitize_segment(get_author(row)),
            )
            target = unique_target(out_dir / sanitize_segment(row["english_topic_category"]) / filename)
            planned.append((source_pdf, target))
            if not dry_run:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_pdf, target)
    return planned


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="UTF-8 CSV manifest with reviewed metadata")
    parser.add_argument("--out", type=Path, required=True, help="Output folder for organized PDFs")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    planned = copy_from_manifest(args.manifest.resolve(), args.out.resolve(), args.dry_run)
    action = "Planned" if args.dry_run else "Copied"
    print(f"{action} {len(planned)} PDF files into {args.out.resolve()}")
    for source, target in planned:
        print(f"{source} -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
