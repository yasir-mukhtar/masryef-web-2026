"""Build a dotted land map (single SVG path of dots) from a world-atlas TopoJSON file.

Usage: python3 -I dotmap.py <land-50m.json> <out.json> [width_px]
Writes JSON with the dots path, the map size and projected office pin positions.
"""
import json
import sys

LON0, LON1 = 28.0, 152.0    # map window, degrees east
LAT0, LAT1 = 48.0, -46.0    # top, bottom (degrees north)
STEP = 1.55                 # degrees between dots
W = int(sys.argv[3]) if len(sys.argv) > 3 else 800   # svg width in px
R = round(2.45 * W / 800, 2)                        # dot radius in px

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


def ring_coords(idx_list):
    out = []
    for i in idx_list:
        pts = arcs[i] if i >= 0 else list(reversed(arcs[~i]))
        if out:
            pts = pts[1:]
        out.extend(pts)
    return out


obj = topo["objects"]["land"]
geoms = obj["geometries"] if obj["type"] == "GeometryCollection" else [obj]
polys = []
for g in geoms:
    if g["type"] == "Polygon":
        polys.append([ring_coords(r) for r in g["arcs"]])
    elif g["type"] == "MultiPolygon":
        for p in g["arcs"]:
            polys.append([ring_coords(r) for r in p])

# bounding boxes for quick rejection
boxes = []
for rings in polys:
    xs = [p[0] for p in rings[0]]
    ys = [p[1] for p in rings[0]]
    boxes.append((min(xs), max(xs), min(ys), max(ys)))


def inside_ring(x, y, ring):
    c = False
    n = len(ring)
    j = n - 1
    for i in range(n):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y):
            xint = (xj - xi) * (y - yi) / (yj - yi) + xi
            if x < xint:
                c = not c
        j = i
    return c


def on_land(lon, lat):
    for rings, (x0, x1, y0, y1) in zip(polys, boxes):
        if lon < x0 or lon > x1 or lat < y0 or lat > y1:
            continue
        if inside_ring(lon, lat, rings[0]) and not any(inside_ring(lon, lat, h) for h in rings[1:]):
            return True
    return False


scale = W / (LON1 - LON0)
H = round((LAT0 - LAT1) * scale)


def proj(lon, lat):
    return ((lon - LON0) * scale, (LAT0 - lat) * scale)


dots = []
lat = LAT0
row = 0
while lat >= LAT1:
    lon = LON0 + (STEP / 2 if row % 2 else 0)   # offset rows for a hex-like texture
    while lon <= LON1:
        if on_land(lon, lat):
            dots.append(proj(lon, lat))
        lon += STEP
    lat -= STEP
    row += 1

d = []
for x, y in dots:
    d.append(f"M{x - R:.1f} {y:.1f}a{R} {R} 0 1 0 {2 * R} 0a{R} {R} 0 1 0 {-2 * R} 0")

pins = {
    "kl": proj(101.69, 3.14),
    "dubai": proj(55.27, 25.20),
    "perth": proj(115.86, -31.95),
}
json.dump({"w": W, "h": H, "r": R, "count": len(dots), "path": "".join(d), "pins": pins}, open(sys.argv[2], "w"))
print("dots", len(dots), "size", W, H, "pins", {k: (round(v[0]), round(v[1])) for k, v in pins.items()})
