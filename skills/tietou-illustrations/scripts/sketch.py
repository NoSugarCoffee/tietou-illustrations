"""Draw a diagram as SVG in the same hand as the Tietou illustrations.

A diagram is a short Python script that builds a Sheet and saves it:

    from sketch import Sheet

    sheet = Sheet(980, 300, title="参数被切成五段", subtitle="拼完之前解析不了")
    sheet.box(210, 96, 92, 40, kind="accent")
    sheet.code(256, 121, '{"pa', anchor="middle", bold=True)
    sheet.tietou(820, 150, 110, pose="puzzled")
    sheet.save("half-json.svg")

Every shape goes through this module, so every diagram gets the same paper,
line, wash and lettering. The palette is closed: ink, grey, and one accent,
the red of Tietou's hair band.
"""

from __future__ import annotations

import base64
import html
import math
import random
import struct
import zlib
from pathlib import Path

INK = "#1a1a1a"
GREY = "#6f6f6f"
PENCIL = "#b4b4b0"
WASH = "#ececea"
# The red of Tietou's hair band, measured on assets/anchor.png.
ACCENT = "#ce382e"
ACCENT_WASH = "#f8dedb"
PAPER = "#ffffff"
# Lettering keeps this far from the sheet's edge; save() refuses a sheet that breaks it.
MARGIN = 20

HAND_FONT = "'Kaiti SC', 'STKaiti', 'KaiTi', 'Noto Serif SC', serif"
CODE_FONT = "'SF Mono', 'Menlo', 'Consolas', 'Kaiti SC', 'STKaiti', 'KaiTi', monospace"

TEXT_TONES = {"ink": INK, "grey": GREY, "accent": ACCENT, "pencil": PENCIL}
LINE_TONES = {"ink": INK, "grey": GREY, "accent": ACCENT, "pencil": PENCIL}

# Tietou alone on white paper, one PNG per pose, cut to her outline by cut_pose.py.
CUTOUTS = Path(__file__).resolve().parent.parent / "assets" / "cutouts"

Part = tuple[str, str, bool]  # text, tone, bold


def text_width(text: str, size: float, mono: bool) -> float:
    """Estimate the rendered width; good enough to place a strike-through or check an overflow."""
    wide = sum(1 for ch in text if ord(ch) > 0x2E7F)
    narrow = len(text) - wide
    return wide * size + narrow * size * (0.6 if mono else 0.5)


class Sheet:
    """One diagram on white paper."""

    def __init__(self, width: int, height: int, title: str, subtitle: str | None = None):
        self.width, self.height = width, height
        self._washes: list[str] = []
        self._strokes: list[str] = []
        self._texts: list[str] = []
        self._extents: list[tuple[float, float, str]] = []
        self._label = title
        self.label(30, 40, title, size=20, bold=True)
        if subtitle:
            self.label(30, 64, subtitle, size=13.5, tone="grey")

    # Shapes

    def box(self, x: float, y: float, w: float, h: float, kind: str = "plain") -> None:
        """kind: plain (outline), wash (grey), accent (the one thing to look at), todo (dashed, not there yet)."""
        corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
        fill = {"wash": WASH, "accent": ACCENT_WASH}.get(kind)
        if fill:
            rng = self._rng("fill", x, y, w, h)
            points = " ".join(f"{px + rng.uniform(-1, 1):.1f},{py + rng.uniform(-1, 1):.1f}" for px, py in corners)
            self._washes.append(f'<polygon points="{points}" fill="{fill}"/>')
        tone, weight, dashed = ("pencil", 1.3, True) if kind == "todo" else ("ink", 2.1 if kind == "accent" else 1.5, False)
        for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1]):
            self.line(ax, ay, bx, by, tone=tone, weight=weight, dashed=dashed, overshoot=0 if dashed else 1.6)

    def line(self, x1: float, y1: float, x2: float, y2: float, tone: str = "ink", weight: float = 1.5,
             dashed: bool = False, overshoot: float = 0) -> None:
        """A stroke that bows and misses its ends a little, the way a ruler-free line does."""
        rng = self._rng("line", x1, y1, x2, y2)
        length = math.hypot(x2 - x1, y2 - y1) or 1
        ux, uy = (x2 - x1) / length, (y2 - y1) / length
        nx, ny = -uy, ux
        bow = min(2.4, 0.6 + length * 0.006)
        x1, y1 = x1 - ux * overshoot + rng.uniform(-0.8, 0.8), y1 - uy * overshoot + rng.uniform(-0.8, 0.8)
        x2, y2 = x2 + ux * overshoot + rng.uniform(-0.8, 0.8), y2 + uy * overshoot + rng.uniform(-0.8, 0.8)
        a, b = rng.uniform(-bow, bow), rng.uniform(-bow, bow)
        c1 = (x1 + (x2 - x1) / 3 + nx * a, y1 + (y2 - y1) / 3 + ny * a)
        c2 = (x1 + (x2 - x1) * 2 / 3 + nx * b, y1 + (y2 - y1) * 2 / 3 + ny * b)
        dash = ' stroke-dasharray="6,5"' if dashed else ""
        self._strokes.append(
            f'<path d="M {x1:.1f} {y1:.1f} C {c1[0]:.1f} {c1[1]:.1f}, {c2[0]:.1f} {c2[1]:.1f}, {x2:.1f} {y2:.1f}" '
            f'fill="none" stroke="{LINE_TONES[tone]}" stroke-width="{weight}" stroke-linecap="round"{dash}/>'
        )

    def arrow(self, x1: float, y1: float, x2: float, y2: float, tone: str = "accent", weight: float = 1.8,
              dashed: bool = False) -> None:
        """A line with an open two-stroke head at (x2, y2)."""
        self.line(x1, y1, x2, y2, tone=tone, weight=weight, dashed=dashed)
        angle = math.atan2(y2 - y1, x2 - x1)
        for side in (-1, 1):
            a = angle + math.pi + side * 0.42
            self.line(x2, y2, x2 + math.cos(a) * 11, y2 + math.sin(a) * 11, tone=tone, weight=weight)

    def bracket(self, x: float, y1: float, y2: float, depth: float = 14, tone: str = "ink") -> None:
        """A square bracket whose back is at x and whose arms point left by depth (negative depth: right)."""
        self.line(x - depth, y1, x, y1, tone=tone)
        self.line(x, y1, x, y2, tone=tone)
        self.line(x, y2, x - depth, y2, tone=tone)

    def mark(self, x: float, y: float, what: str) -> None:
        """what: cross, check or dot, drawn in the accent colour and centred on (x, y)."""
        if what == "cross":
            self.line(x - 6, y - 6, x + 6, y + 6, tone="accent", weight=2.2)
            self.line(x + 6, y - 6, x - 6, y + 6, tone="accent", weight=2.2)
        elif what == "check":
            self.line(x - 7, y, x - 2, y + 6, tone="accent", weight=2.4)
            self.line(x - 2, y + 6, x + 8, y - 7, tone="accent", weight=2.4)
        elif what == "dot":
            self._washes.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{ACCENT}"/>')
        else:
            raise ValueError(f"unknown mark {what!r}; use cross, check or dot")

    def tietou(self, x: float, y: float, height: float, pose: str) -> None:
        """Put Tietou on the sheet with her top-left corner at (x, y); pose names a file in assets/cutouts."""
        data = (CUTOUTS / f"{pose}.png").read_bytes()
        pixel_width, pixel_height = struct.unpack(">II", data[16:24])  # the PNG header's IHDR chunk
        width = height * pixel_width / pixel_height
        # Embedded, not linked: an SVG shown through <img> or on GitHub may not load other files.
        self._washes.append(
            f'<image x="{x}" y="{y}" width="{width:.1f}" height="{height}" '
            f'href="data:image/png;base64,{base64.b64encode(data).decode()}"/>'
        )

    # Lettering

    def label(self, x: float, y: float, text: str | list[Part], size: float = 15, anchor: str = "start",
              tone: str = "ink", bold: bool = False, strike: bool = False) -> None:
        """Prose written by the author, in the hand font."""
        self._text(x, y, text, size, anchor, tone, bold, strike, mono=False)

    def code(self, x: float, y: float, text: str | list[Part], size: float = 13, anchor: str = "start",
             tone: str = "ink", bold: bool = False, strike: bool = False) -> None:
        """A string copied character for character from code or program output, in the code font."""
        self._text(x, y, text, size, anchor, tone, bold, strike, mono=True)

    def _text(self, x, y, text, size, anchor, tone, bold, strike, mono) -> None:
        parts: list[Part] = [(text, tone, bold)] if isinstance(text, str) else text
        spans = "".join(
            f'<tspan fill="{TEXT_TONES[t]}" font-weight="{700 if b else 400}">{html.escape(s)}</tspan>' for s, t, b in parts
        )
        font = CODE_FONT if mono else HAND_FONT
        self._texts.append(
            f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-family="{font}" '
            f'xml:space="preserve">{spans}</text>'
        )
        width = text_width("".join(s for s, _, _ in parts), size, mono)
        left = {"start": x, "middle": x - width / 2, "end": x - width}[anchor]
        self._extents.append((left, left + width, "".join(s for s, _, _ in parts)))
        if strike:
            self.line(left - 2, y - size * 0.32, left + width + 2, y - size * 0.32, tone="pencil", weight=1.3)

    # Output

    def save(self, path: str) -> None:
        clipped = [text for left, right, text in self._extents if left < MARGIN or right > self.width - MARGIN]
        if clipped:
            raise ValueError(f"text runs off the {self.width}-wide sheet; widen the sheet or move it: {clipped}")
        body = "\n  ".join(self._washes + self._strokes + self._texts)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" role="img" '
            f'aria-label="{html.escape(self._label)}">\n'
            f'  <rect width="100%" height="100%" fill="{PAPER}"/>\n  {body}\n</svg>\n'
        )
        with open(path, "w", encoding="utf-8") as out:
            out.write(svg)

    @staticmethod
    def _rng(*key) -> random.Random:
        # Seeded by the shape itself, so regenerating a diagram reproduces it byte for byte.
        return random.Random(zlib.crc32(repr(key).encode()))
