"""Draw the home-screen icons for the standalone web version into icons/.

Usage:  python3 src/make_icons.py      (needs cairosvg)
"""
import os, cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "icons")
os.makedirs(OUT, exist_ok=True)

def icon(radius, scale):
    # Teal tile (the learner's shirt color), white disc, and the three deal sizes:
    # a big red warning triangle with green and yellow dots below.
    s = scale
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
<rect width="512" height="512" rx="{radius}" fill="#2bb3a3"/>
<g transform="translate(256 256) scale({s})">
  <circle r="200" fill="#ffffff"/>
  <path d="M 0 -128 L 118 74 L -118 74 Z" fill="#c62828" stroke="#c62828" stroke-width="30" stroke-linejoin="round"/>
  <rect x="-15" y="-66" width="30" height="88" rx="13" fill="#ffffff"/>
  <circle cy="50" r="17" fill="#ffffff"/>
  <circle cx="-34" cy="138" r="20" fill="#237a3b"/>
  <circle cx="34" cy="138" r="20" fill="#f4b400"/>
</g>
</svg>"""

for name, size, radius, scale in [
    ("icon-192.png", 192, 96, 1.0),
    ("icon-512.png", 512, 96, 1.0),
    ("apple-touch-icon.png", 180, 0, 1.0),       # iOS rounds the corners itself
    ("icon-maskable-512.png", 512, 0, 0.78),     # keeps the art inside the safe zone
]:
    cairosvg.svg2png(bytestring=icon(radius, scale).encode(), write_to=os.path.join(OUT, name),
                     output_width=size, output_height=size)
    print(name)
