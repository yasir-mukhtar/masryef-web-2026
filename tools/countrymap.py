"""The Impact section's world map (docs/17, 2.9): a dotted world with the 13 countries Masryef's
clients come from in flame orange, the rest of the land in pale peach, and thin light-blue rays
from Kuala Lumpur to each country.

Usage: python3 -I tools/countrymap.py <world-atlas countries-50m.json>
  (world-atlas@2.0.2, https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-50m.json, Natural
  Earth data, public domain)

Writes public/art/impact-map.svg and the "map" key of src/data/art.json (the Kuala Lumpur pin, in
percent of the map's size). Nothing else in art.json is touched, and no other art is re-exported:
tools/build_site_art.py no longer draws this map.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# the 13 countries, by ISO 3166 numeric id, with a point inside each for its ray (and a forced dot
# for the two too small to catch one at this spacing)
CLIENTS = {
    "458": ("Malaysia", 101.7, 3.1),
    "702": ("Singapore", 103.82, 1.35),
    "360": ("Indonesia", 106.8, -6.2),
    "608": ("Philippines", 121.0, 14.6),
    "344": ("Hong Kong", 114.17, 22.32),
    "156": ("China", 104.0, 33.0),
    "410": ("South Korea", 127.8, 36.4),
    "392": ("Japan", 138.5, 36.2),
    "356": ("India", 78.9, 21.5),
    "682": ("Saudi Arabia", 45.0, 24.0),
    "826": ("United Kingdom", -1.5, 52.6),
    "840": ("United States", -98.0, 39.0),
    "643": ("Russia", 50.0, 56.5),
}
FORCED = {"702", "344"}
KL = (101.69, 3.14)

W = 588                       # svg width, px (the tile's width at 1440)
LON0, LON1 = -128.0, 156.0    # world window, degrees east
LAT0, LAT1 = 74.0, -46.0      # top, bottom
SCALE = W / (LON1 - LON0)
H = round((LAT0 - LAT1) * SCALE)
STEP = 2.5                    # degrees between dots
R = 1.55                      # dot radius, px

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


countries = []  # (id, [polygon rings], bbox)
for g in topo["objects"]["countries"]["geometries"]:
    polys = []
    if g["type"] == "Polygon":
        polys.append([ring_coords(r) for r in g["arcs"]])
    elif g["type"] == "MultiPolygon":
        for p in g["arcs"]:
            polys.append([ring_coords(r) for r in p])
    for rings in polys:
        xs = [p[0] for p in rings[0]]
        ys = [p[1] for p in rings[0]]
        # a piece that crosses the antimeridian (Russia, Fiji, Antarctica) is unwrapped onto 0-360°
        # east, so it does not fill a whole band of the map; country_at tests it at lon + 360
        if max(xs) - min(xs) > 300:
            rings = [[(x + 360 if x < 0 else x, y) for x, y in r] for r in rings]
            xs = [p[0] for p in rings[0]]
        countries.append((str(g.get("id", "")), rings, (min(xs), max(xs), min(ys), max(ys))))


def inside_ring(x, y, ring):
    c = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def country_at(lon, lat):
    for cid, rings, (x0, x1, y0, y1) in countries:
        for x in (lon, lon + 360):
            if x0 <= x <= x1 and y0 <= lat <= y1:
                if inside_ring(x, lat, rings[0]) and not any(inside_ring(x, lat, h) for h in rings[1:]):
                    return cid
    return None


def proj(lon, lat):
    return ((lon - LON0) * SCALE, (LAT0 - lat) * SCALE)


def dot(x, y):
    return f"M{x - R:.1f} {y:.1f}a{R} {R} 0 1 0 {2 * R:.2f} 0a{R} {R} 0 1 0 {-2 * R:.2f} 0"


land, lit = [], []
seen = set()
lat, row = LAT0, 0
while lat >= LAT1:
    lon = LON0 + (STEP / 2 if row % 2 else 0)  # offset rows for a hex-like texture
    while lon <= LON1:
        cid = country_at(lon, lat)
        if cid:
            (lit if cid in CLIENTS else land).append(dot(*proj(lon, lat)))
            seen.add(cid)
        lon += STEP
    lat -= STEP
    row += 1
for cid in FORCED:
    _, lon, la = CLIENTS[cid]
    lit.append(dot(*proj(lon, la)))
missing = [CLIENTS[c][0] for c in CLIENTS if c not in seen and c not in FORCED]
if missing:
    sys.exit(f"no dot fell inside: {missing}")

kl = proj(*KL)
rays = []
for cid, (name, lon, la) in CLIENTS.items():
    if cid == "458":
        continue
    q = proj(lon, la)
    dist = ((q[0] - kl[0]) ** 2 + (q[1] - kl[1]) ** 2) ** 0.5
    mx, my = (kl[0] + q[0]) / 2, (kl[1] + q[1]) / 2 - min(60, 0.22 * dist)
    rays.append(
        f'<path d="M{kl[0]:.1f} {kl[1]:.1f}Q{mx:.1f} {my:.1f} {q[0]:.1f} {q[1]:.1f}" fill="none" stroke="#709CD0" '
        f'stroke-opacity=".7" stroke-width="1" stroke-dasharray="1.5 3.5" stroke-linecap="round"/>'
        f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="2.6" fill="#709CD0"/>'
    )
pin = (f'<circle cx="{kl[0]:.1f}" cy="{kl[1]:.1f}" r="11" fill="#E8501C" fill-opacity=".18"/>'
       f'<circle cx="{kl[0]:.1f}" cy="{kl[1]:.1f}" r="5" fill="#E8501C"/>'
       f'<circle cx="{kl[0]:.1f}" cy="{kl[1]:.1f}" r="2.2" fill="#FFFFFF"/>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">'
       f'<path d="{"".join(land)}" fill="#EBC9A9"/><path d="{"".join(lit)}" fill="#E8501C"/>{"".join(rays)}{pin}</svg>\n')
(ROOT / "public/art/impact-map.svg").write_text(svg)

art_path = ROOT / "src/data/art.json"
art = json.loads(art_path.read_text())
art["map"] = {"width": W, "height": H, "pins": {"kl": [round(kl[0] / W * 100, 2), round(kl[1] / H * 100, 2)]}}
art_path.write_text(json.dumps(art, indent=2) + "\n")
print(f"{W}x{H}, {len(land)} land dots, {len(lit)} client dots, KL at {kl[0]:.0f},{kl[1]:.0f}")
