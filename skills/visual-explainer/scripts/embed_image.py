#!/usr/bin/env python3
"""Inject one local reference image into an HTML fragment as a data URI."""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
from pathlib import Path


def detect_mime(data: bytes, image: Path) -> str:
    if data.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return "image/gif"
    if len(data) >= 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    if data.lstrip().startswith((b"<svg", b"<?xml")):
        return "image/svg+xml"
    guessed, _ = mimetypes.guess_type(str(image))
    return guessed or "application/octet-stream"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Embed one local image into an HTML fragment as a data URI."
    )
    parser.add_argument("template", type=Path, help="HTML fragment with a placeholder")
    parser.add_argument("image", type=Path, help="local reference image")
    parser.add_argument("out", type=Path, help="final HTML fragment to write")
    parser.add_argument(
        "--placeholder",
        default="__REFERENCE_IMAGE__",
        help="token in the template to replace (default: __REFERENCE_IMAGE__)",
    )
    parser.add_argument(
        "--max-mb",
        type=float,
        default=0.9,
        help="warn when the output exceeds this many MiB (default: 0.9)",
    )
    args = parser.parse_args()

    if not args.template.is_file():
        parser.error(f"template not found: {args.template}")
    if not args.image.is_file():
        parser.error(f"image not found: {args.image}")

    html = args.template.read_text(encoding="utf-8-sig")
    count = html.count(args.placeholder)
    if count == 0:
        parser.error(f"placeholder {args.placeholder!r} was not found in {args.template}")

    data = args.image.read_bytes()
    if not data:
        parser.error(f"image is empty: {args.image}")
    mime = detect_mime(data, args.image)
    if not mime.startswith("image/"):
        parser.error(f"unsupported image type ({mime}): {args.image}")

    data_uri = f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"
    result = html.replace(args.placeholder, data_uri)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(result, encoding="utf-8", newline="\n")

    out_bytes = args.out.stat().st_size
    limit = int(args.max_mb * 1024 * 1024)
    warning = None
    if out_bytes > limit:
        warning = (
            f"output is {out_bytes / 1024 / 1024:.2f} MiB, above "
            f"{args.max_mb:.2f} MiB; shrink or recompress the image"
        )

    print(
        json.dumps(
            {
                "out": str(args.out),
                "bytes": out_bytes,
                "image_bytes": len(data),
                "mime": mime,
                "placeholder_count": count,
                "warning": warning,
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())