"""Rasterise world land polygons into a 1-bit equirectangular PNG mask for the sunrise hero.

Usage: python3 -I landmask.py <land-50m.json> <out.png>
The mask covers latitudes 80N..60S at 0.1 degree per pixel (3600 x 1400).
"""
import json
import sys

from PIL import Image, ImageDraw

RES = 10                    # pixels per degree
LAT_TOP, LAT_BOTTOM = 80, -60
W, H = 360 * RES, 180 * RES

topo = json.load(open(sys.argv[1]))
sx, sy = topo["transform"]["scale"]
tx, ty = topo["transform"]["translate"]

arcs = []
for arc in topo["arcs"]:
    x = y = 0
    pts = []
    for dx, dy in arc:
        x += dx
        y += dy
        pts.append((x * sx + tx, y * sy + ty))
    arcs.append(pts)


def ring(idx_list):
    out = []
    for i in idx_list:
        pts = arcs[i] if i >= 0 else list(reversed(arcs[~i]))
        out.extend(pts[1:] if out else pts)
    # unwrap rings that cross the antimeridian (Fiji, Chukotka) so no edge spans the whole map
    shift, prev, lons = 0, None, []
    for lon, _ in out:
        if prev is not None and lon + shift - prev > 180:
            shift -= 360
        elif prev is not None and lon + shift - prev < -180:
            shift += 360
        prev = lon + shift
        lons.append(prev)
    return [((lon + 180) * RES, (90 - lat) * RES) for lon, (_, lat) in zip(lons, out)]


def fill(pts, value):
    for off in (-360 * RES, 0, 360 * RES):    # draw wrapped copies; PIL clips what falls outside
        draw.polygon([(x + off, y) for x, y in pts], fill=value)


obj = topo["objects"]["land"]
geoms = obj["geometries"] if obj["type"] == "GeometryCollection" else [obj]
img = Image.new("L", (W, H), 0)
draw = ImageDraw.Draw(img)
for g in geoms:
    polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]
    for p in polys:
        fill(ring(p[0]), 255)
        for hole in p[1:]:
            fill(ring(hole), 0)

top = (90 - LAT_TOP) * RES
img = img.crop((0, top, W, top + (LAT_TOP - LAT_BOTTOM) * RES)).point(lambda v: 255 if v > 127 else 0).convert("1")
img.save(sys.argv[2], optimize=True)
print("mask", img.size, "->", sys.argv[2])
