#!/usr/bin/env python3
"""Generate QR code PNG for book → free course URL."""

import argparse
from pathlib import Path

try:
    import qrcode
except ImportError:
    raise SystemExit("Install dependency: pip install qrcode[pil]")


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate QR code for book print")
    parser.add_argument("--url", required=True, help="Target URL (free course enrollment)")
    parser.add_argument(
        "--output",
        default="assets/qr/book-course-qr.png",
        help="Output PNG path",
    )
    parser.add_argument(
        "--size",
        type=int,
        default=10,
        help="Box size (pixels per module); increase for higher print DPI",
    )
    args = parser.parse_args()

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=args.size,
        border=4,
    )
    qr.add_data(args.url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output)

    print(f"QR code saved: {output.resolve()}")
    print(f"Target URL: {args.url}")
    print("Print at minimum 1 inch x 1 inch at 300 DPI for reliable scanning.")


if __name__ == "__main__":
    main()
