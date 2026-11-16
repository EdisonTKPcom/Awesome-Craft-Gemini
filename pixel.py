#!/usr/bin/env python3
"""Notebook-and-desk pixel banner for Awesome Craft Gemini. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Ink-and-paper desk under an amber lamp (original palette, not a product colourway)
wall = ["#14110e", "#1a1713", "#201d18", "#26231d", "#2c2923", "#322f29", "#38352f"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0e0c0a")
r(0, 28, W, 1, "#5a4a32")

title = "CRAFT GEMINI"
tx, ty = 26, 2

def glyph(ch, x, y, col="#f3ead6"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f3ead6")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#e2b86a", "#8fbfb0", "#d7c4a0", "#c2b38a"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#4a3c28")
r(2, 28, 96, 5, "#2a2216")
r(2, 28, 96, 1, "#6a5a40")

# Open notebook on the left
r(6, 14, 28, 12, "#efe6d4")
r(6, 14, 28, 1, "#c2b38a")
r(20, 14, 1, 12, "#8a7a60")  # spine
r(8, 17, 10, 1, "#5a4a32")
r(8, 19, 11, 1, "#5a4a32")
r(8, 21, 8, 1, "#8a7a60")
r(22, 17, 9, 1, "#5a4a32")
r(22, 19, 10, 1, "#5a4a32")
r(22, 21, 7, 1, "#8a7a60")
# lamp
r(16, 10, 8, 2, "#e2b86a", "glow")
r(19, 12, 2, 2, "#8a7a60")

# Chat terminal in the centre
r(38, 12, 30, 14, "#121416")
r(38, 12, 30, 1, "#8fbfb0")
r(38, 12, 1, 14, "#2c3436")
r(67, 12, 1, 14, "#2c3436")
r(38, 25, 30, 1, "#2c3436")
r(41, 15, 8, 1, "#e2b86a", "led")
r(41, 17, 18, 1, "#d7c4a0")
r(43, 19, 16, 1, "#8fbfb0", "led2")
r(41, 21, 12, 1, "#c2b38a")
r(41, 23, 6, 1, "#4a5550")

# Right: stacked source tiles (pages, not a logo)
r(72, 13, 22, 13, "#1a1c18")
r(72, 13, 22, 1, "#d7c4a0")
r(74, 16, 8, 3, "#2a3228")
r(75, 17, 6, 1, "#8fbfb0", "glow")
r(84, 16, 8, 3, "#322a1c")
r(85, 17, 6, 1, "#e2b86a", "glow2")
r(74, 20, 8, 3, "#2a2418")
r(75, 21, 6, 1, "#d7c4a0", "glow3")
r(84, 20, 8, 3, "#1e2a28")
r(85, 21, 6, 1, "#8fbfb0", "led")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; notebook open, sources in reach"
    f'<tspan class="blink">_</tspan></text>'
)


svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-gemini.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
