"""Run with Python 3, Pillow 10.2.0 and DejaVu Sans (regular, bold and mono)."""

from math import exp
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUTPUT = Path(__file__).resolve().parents[1] / "images" / "sources-overview.png"
S = 3
INK, MUTED, RULE = "#142f49", "#425d72", "#d4e1e8"
TEAL, BLUE = "#006e68", "#215c9f"


def box(draw, bounds, fill, radius=0, outline=None):
    draw.rounded_rectangle(tuple(v * S for v in bounds), radius * S, fill, outline, S)


def label(draw, x, y, value, size=14, color=INK, face="", anchor="lm"):
    font = ImageFont.truetype(f"DejaVuSans{face}.ttf", round(size * S))
    draw.text((x * S, y * S), value, color, font, anchor=anchor)


def plot(draw):
    # Synthetic first-order conversion, k = 0.30 / min.
    def point(t):
        return 63 + 37 * t, 269 - 170 * (1 - exp(-0.30 * t))

    for percent in range(0, 101, 25):
        y = 269 - 1.7 * percent
        box(draw, (63, y, 433, y + 1), RULE)
        label(draw, 52, y, str(percent), 14, MUTED, anchor="rm")
    for minute in range(0, 11, 2):
        x = point(minute)[0]
        box(draw, (x, 99, x + 1, 269), RULE)
        label(draw, x, 285, str(minute), 14, MUTED, anchor="mm")
    label(draw, 248, 306, "Time (min)", 15, anchor="mm")
    for x, y, name in [(137, 269, "x1"), (359, 269, "x2"),
                       (63, 226.5, "y1"), (63, 141.5, "y2")]:
        box(draw, (x - 8, y - 1.4, x + 8, y + 1.4), BLUE)
        box(draw, (x - 1.4, y - 8, x + 1.4, y + 8), BLUE)
        label(draw, x + 11, y - 12, name, 14, BLUE, "-Bold")

    curve = [point(i / 20) for i in range(201)]
    draw.line([(x * S, y * S) for x, y in curve], TEAL, 4 * S)
    for x, y in curve[10::15]:
        draw.ellipse(((x - 5) * S, (y - 5) * S, (x + 5) * S, (y + 5) * S),
                     "#ffda63", INK, 2 * S)
    box(draw, (240, 198, 430, 252), "white", 8, RULE)
    draw.ellipse(((258 - 5) * S, (213 - 5) * S, (258 + 5) * S, (213 + 5) * S),
                 "#ffda63", INK, 2 * S)
    label(draw, 275, 213, "Recovered points", 15, INK, "-Bold")
    label(draw, 252, 237, "+  Calibration ticks", 15, BLUE, "-Bold")
    label(draw, 24, 342, "Outputs   CSV  ·  provenance JSON  ·  QA overlay", 15, TEAL, "-Bold")
    label(draw, 24, 365, "CSV   series, x, y, pixel_x, pixel_y", 15, INK, "Mono")


def audit(draw):
    rows = [
        ("vapor", "10.5555/vapor", "Crossref", "Metadata match", "VERIFIED", TEAL, "#d5f3eb"),
        ("rates", "10.5555/rates", "DataCite", "Year differs", "MISMATCH", "#874905", "#ffebc6"),
        ("film", "10.5555/film", "OpenAlex", "Retraction flag", "RETRACTED", "#a0233f", "#ffe1e7"),
        ("draft", "arXiv:2501.00000", "arXiv", "No record found", "UNVERIFIED", MUTED, "#e5edf4"),
    ]
    for x, title in [(511, "Key / identifier"), (678, "Registry / finding"), (832, "Status")]:
        label(draw, x, 99, title, 14, MUTED, "-Bold")
    for i, (key, identifier, registry, reason, status, color, background) in enumerate(rows):
        y = 139 + i * 52
        box(draw, (511, y - 26, 936, y - 25), RULE)
        label(draw, 511, y - 10, "demo_" + key, 15, INK, "-Bold")
        label(draw, 511, y + 10, identifier, 14, MUTED, "Mono")
        label(draw, 678, y - 10, registry, 15, INK, "-Bold")
        label(draw, 678, y + 10, reason, 14, MUTED)
        box(draw, (816, y - 15, 939, y + 15), background, 6)
        label(draw, 877.5, y, status, 14, color, "-Bold", "mm")
    label(draw, 511, 342, "4 entries checked", 15, TEAL, "-Bold")
    label(draw, 511, 365, "1 verified   ·   1 mismatch   ·   1 retracted   ·   1 unverified", 14)


def main():
    image = Image.new("RGB", (960 * S, 384 * S), "#f2f6f9")
    draw = ImageDraw.Draw(image)
    for x, skill, title, subtitle in [
        (0, "A    pse-sources:digitize", "Calibrated plot digitization",
         "Synthetic first-order reaction   ·   Conversion (%)"),
        (487, "B    pse-sources:cite", "Citation and retraction audit",
         "Illustrative report   ·   Fictional references"),
    ]:
        box(draw, (x + 2, 2, x + 471, 382), "white", 12, RULE)
        label(draw, x + 24, 24, skill, 15, TEAL, "Mono")
        label(draw, x + 24, 50, title, 24, INK, "-Bold")
        label(draw, x + 24, 76, subtitle, 15, MUTED)
        box(draw, (x + 5, 325, x + 468, 378), "#edf6f6", 8)
    plot(draw)
    audit(draw)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUTPUT, dpi=(206, 206))


if __name__ == "__main__":
    main()
