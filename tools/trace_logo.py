"""Trace the Masryef logo PNG into an SVG with two paths (orange arc, blue wordmark).

Usage: <venv>/bin/python trace_logo.py <logo.png> <out.svg>
"""
import sys

import numpy as np
import potrace
from PIL import Image, ImageFilter

SCALE = 4
im = Image.open(sys.argv[1]).convert("RGBA")
W, H = im.size
big = im.resize((W * SCALE, H * SCALE), Image.LANCZOS)
a = np.asarray(big).astype(np.float32)
r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]

def smooth_mask(sel):
    """Soft coverage mask from alpha, blurred, then thresholded at 50% for smooth contours."""
    cov = np.where(sel, al, 0).astype(np.uint8)
    img = Image.fromarray(cov).filter(ImageFilter.GaussianBlur(radius=2.2))
    return np.asarray(img) > 127


hue_orange = (r > g + 20) & (r > b + 50)
hue_blue = b > r + 20
orange = smooth_mask(hue_orange)
blue = smooth_mask(hue_blue)


def to_path(mask):
    bm = potrace.Bitmap(~mask)
    plist = bm.trace(turdsize=40, alphamax=1.15, opticurve=True, opttolerance=0.5)
    parts = []
    for curve in plist:
        sx, sy = curve.start_point.x / SCALE, curve.start_point.y / SCALE
        parts.append(f"M{sx:.2f} {sy:.2f}")
        for seg in curve.segments:
            if seg.is_corner:
                parts.append(f"L{seg.c.x / SCALE:.2f} {seg.c.y / SCALE:.2f}L{seg.end_point.x / SCALE:.2f} {seg.end_point.y / SCALE:.2f}")
            else:
                parts.append(
                    f"C{seg.c1.x / SCALE:.2f} {seg.c1.y / SCALE:.2f} {seg.c2.x / SCALE:.2f} {seg.c2.y / SCALE:.2f} {seg.end_point.x / SCALE:.2f} {seg.end_point.y / SCALE:.2f}"
                )
        parts.append("Z")
    return "".join(parts)


arc = to_path(orange)
word = to_path(blue)
svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    f'<path id="arc" d="{arc}" fill="#F49830" fill-rule="evenodd"/>'
    f'<path id="wordmark" d="{word}" fill="#709CD0" fill-rule="evenodd"/>'
    "</svg>"
)
open(sys.argv[2], "w").write(svg)
print("svg bytes", len(svg), "arc", len(arc), "word", len(word), "size", W, H)
