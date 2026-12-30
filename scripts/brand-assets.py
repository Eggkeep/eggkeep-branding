#!/usr/bin/env python3
"""Generate the Eggkeep logo variants from the master SVG.

The master (logo/svg/eggkeep-logo.svg) holds three groups of flat shapes on a blue square: the
penguin (six colour layers), the egg (two shapes) and the wordmark (one outline). Every variant is
the same shapes, cropped, moved or with the wordmark in another colour. Nothing is redrawn.

No file uses clip-path or a mask: Qt, which draws the icons on a KDE desktop, ignores them.

Usage:
  scripts/brand-assets.py            # write SVG variants, PNG exports, icons and favicon.ico
  scripts/brand-assets.py --no-png   # SVG variants only
  scripts/brand-assets.py --check    # exit 1 if a committed SVG variant is stale or uses clip-path

PNG export needs rsvg-convert (Debian/Ubuntu package librsvg2-bin).
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_DIR = ROOT / "logo" / "svg"
PNG_DIR = ROOT / "logo" / "png"
MASTER = SVG_DIR / "eggkeep-logo.svg"

BLUE = "#248de0"
NAVY = "#1f2e45"
WHITE = "#ffffff"
SHAPE = re.compile(r'<path fill="[^"]+"[^>]*? d="[^"]+"\s*/>', re.S)
FIELD = f'<rect x="-8192" y="-8192" width="24576" height="24576" fill="{BLUE}"/>'

# Places on the master (2048 x 2048 units): x, y, width, height of each variant's artboard.
MARK = "682 508 683 732"
MARK_NO_EGG = "682 508 683 729"
TILE = "523 372 1001 1001"
STACKED = "485 504 1072 1098"
WORDMARK = "493.3 1329 1054.4 269"
HORIZONTAL = "-8 -8 2439.4 756"
SOCIAL = "-581.6 -526.6 3586.6 1793.3"


def group(name: str, shapes: list[str]) -> str:
    return f'<g id="{name}">\n' + "\n".join(shapes) + "\n</g>"


def svg(viewbox: str, *parts: str, size: str = "") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}"{size} role="img">\n'
            "<title>Eggkeep</title>\n" + "\n".join(parts) + "\n</svg>\n")


def build() -> dict[str, str]:
    shapes = SHAPE.findall(MASTER.read_text(encoding="utf-8"))
    if len(shapes) != 9 or f'fill="{WHITE}"' not in shapes[8]:
        sys.exit(f"error: expected 6 penguin layers, 2 egg shapes and a white wordmark in {MASTER}")
    penguin = group("ek-penguin", shapes[:6])
    mark = penguin + "\n" + group("ek-egg", shapes[6:8])

    def word(fill: str) -> str:
        return group("ek-wordmark", [shapes[8].replace(f'fill="{WHITE}"', f'fill="{fill}"', 1)])

    def beside(fill: str) -> str:
        return (f'<g transform="translate(-686 -508)">\n{mark}\n</g>\n'
                f'<g transform="translate(790 368) scale(1.55) translate(-501.32 -1440)">\n{word(fill)}\n</g>')

    out = {
        "mark": svg(MARK, mark),
        "mark-no-egg": svg(MARK_NO_EGG, penguin),
        "tile": svg(TILE, FIELD, mark),
        "social-preview": svg(SOCIAL, FIELD, beside(WHITE), size=' width="1280" height="640"'),
    }
    for name, fill in (("navy", NAVY), ("white", WHITE)):
        out[f"wordmark-{name}"] = svg(WORDMARK, word(fill))
        out[f"stacked-{name}"] = svg(STACKED, mark, word(fill))
        out[f"horizontal-{name}"] = svg(HORIZONTAL, beside(fill))
    return {f"eggkeep-{name}.svg": text for name, text in out.items()}


# Width of each PNG export; the height follows from the drawing.
PNGS = {"logo": 1024, "mark": 1024, "mark-no-egg": 1024, "tile": 1024, "social-preview": 1280,
        "wordmark-navy": 1200, "wordmark-white": 1200, "stacked-navy": 1024, "stacked-white": 1024,
        "horizontal-navy": 1600, "horizontal-white": 1600}
ICONS = {"mark": (16, 32, 48, 64, 128, 256, 512), "tile": (16, 32, 64, 128, 180, 256, 512)}


def export_png() -> None:
    rsvg = shutil.which("rsvg-convert") or sys.exit(
        "error: rsvg-convert not found (sudo apt install librsvg2-bin), or use --no-png")

    def draw(name: str, target: Path, width: int, square: bool = False) -> None:
        cmd = [rsvg, "--format=png", "-w", str(width), "-o", str(target)]
        if square:
            cmd += ["-h", str(width), "--keep-aspect-ratio", "--page-width", str(width), "--page-height", str(width)]
        subprocess.run(cmd + [str(SVG_DIR / f"eggkeep-{name}.svg")], check=True)
        print(f"wrote {target.relative_to(ROOT)}")

    (PNG_DIR / "icons").mkdir(parents=True, exist_ok=True)
    for name, width in PNGS.items():
        draw(name, PNG_DIR / f"eggkeep-{name}.png", width)
    for name, sizes in ICONS.items():
        for size in sizes:
            draw(name, PNG_DIR / "icons" / f"eggkeep-{name}-{size}.png", size, square=True)
    images = [(s, (PNG_DIR / "icons" / f"eggkeep-tile-{s}.png").read_bytes()) for s in (16, 32, 64)]
    head, data = struct.pack("<HHH", 0, 1, len(images)), b""
    for size, png in images:
        head += struct.pack("<BBBBHHII", size, size, 0, 0, 1, 32, len(png), 6 + 16 * len(images) + len(data))
        data += png
    (PNG_DIR / "icons" / "favicon.ico").write_bytes(head + data)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--no-png", action="store_true", help="skip PNG export")
    ap.add_argument("--check", action="store_true", help="fail if a committed SVG variant is stale")
    a = ap.parse_args()
    variants = build()
    if a.check:
        bad = [n for n, s in variants.items()
               if not (SVG_DIR / n).is_file() or (SVG_DIR / n).read_text(encoding="utf-8") != s]
        bad += [f"{p.name} (uses clip-path)" for p in sorted(SVG_DIR.glob("*.svg")) if "clip-path" in p.read_text(encoding="utf-8")]
        if bad:
            sys.exit("stale, missing or not drawable by Qt: " + ", ".join(bad) + " (run scripts/brand-assets.py)")
        print("brand assets up to date")
        return
    for name, text in variants.items():
        (SVG_DIR / name).write_text(text, encoding="utf-8")
        print(f"wrote logo/svg/{name}")
    if not a.no_png:
        export_png()


if __name__ == "__main__":
    main()
