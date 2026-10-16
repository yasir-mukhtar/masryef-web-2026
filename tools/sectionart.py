"""Vector art for the section proposals (design/section-boards).

Every SVG is drawn at its final size (width == viewBox), because Figma's HTML importer
ignores viewBox scaling, and every gradient uses objectBoundingBox units.
"""
import base64
import math
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
NAVY, NAVY_950, NAVY_800 = "#0B1838", "#07112A", "#142450"
ORANGE, AMBER, BLUE, BLUE_INK = "#F49830", "#FFC46B", "#709CD0", "#2F5E9E"
INK_500, LINE_200, LINE_300, MIST_300, MIST_500 = "#5F6B85", "#E4E8F0", "#CBD3E1", "#B6C1D9", "#8C98B5"


def b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- logo
_logo = (ROOT / "design/hifi-v2/assets/masryef-logo.svg").read_text()
ARC_D = re.search(r'id="arc" d="([^"]+)"', _logo).group(1)
WORD_D = re.search(r'id="wordmark" d="([^"]+)"', _logo).group(1)


def scale_path(d, s, tx=0.0, ty=0.0):
    res, pair = [], []
    for t in re.findall(r"[MLCZ]|-?\d+(?:\.\d+)?", d):
        if t in "MLCZ":
            res.append(t)
            continue
        pair.append(float(t))
        if len(pair) == 2:
            x, y = pair
            res.append(f"{(x + tx) * s:.2f} {(y + ty) * s:.2f}")
            pair = []
    return " ".join(res).replace(" M", "M").replace(" L", "L").replace(" C", "C").replace(" Z", "Z")


def logo(w, word=BLUE, arc=ORANGE):
    s = w / 873
    h = round(450 * s)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Masryef">'
            f'<path d="{scale_path(ARC_D, s)}" fill="{arc}" fill-rule="evenodd"/>'
            f'<path d="{scale_path(WORD_D, s)}" fill="{word}" fill-rule="evenodd"/></svg>')


def arc_mark(w, color=ORANGE):
    """The logo's arc alone, cropped to its own box (the arc spans x 0..873, y ~0..185 of the logo)."""
    s = w / 873
    h = round(190 * s)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<path d="{scale_path(ARC_D, s)}" fill="{color}" fill-rule="evenodd"/></svg>')


# ---------------------------------------------------------------- sun marker for section labels
def sun(t, mode="light"):
    """28x14 marker: horizon, the sun's arc and the sun at time t (0 rise .. 1 set; >1 night)."""
    W, H, cx, cy, r = 28, 14, 14, 12.5, 10.5
    line = {"light": LINE_300, "dark": "rgba(255,255,255,.28)", "sky": "rgba(255,255,255,.4)"}[mode]
    if t > 1:  # night: sun below the horizon, a small moon instead
        return (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true" fill="none">'
                f'<path d="M1 {cy}H27" stroke="{line}" stroke-width="1.2" stroke-linecap="round"/>'
                f'<path d="M{f(cx - r)} {cy}A{r} {r} 0 0 1 {f(cx + r)} {cy}" stroke="{line}" stroke-width="1.2" stroke-dasharray="1.5 2.5"/>'
                f'<path d="M15.8 3.2a4 4 0 1 0 3.4 6.1a3.2 3.2 0 1 1 -3.4 -6.1Z" fill="{AMBER}"/></svg>')
    a = math.pi * (1 - t)
    sx, sy = cx + r * math.cos(a), cy - r * math.sin(a)
    big = 1 if t > 0.5 else 0
    # the travelled part of the arc in orange, the rest dotted
    return (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true" fill="none">'
            f'<path d="M1 {cy}H27" stroke="{line}" stroke-width="1.2" stroke-linecap="round"/>'
            f'<path d="M{f(cx - r)} {cy}A{r} {r} 0 0 1 {f(cx + r)} {cy}" stroke="{line}" stroke-width="1.2" stroke-dasharray="1.5 2.5"/>'
            f'<path d="M{f(cx - r)} {cy}A{r} {r} 0 0 1 {f(sx)} {f(sy)}" stroke="{ORANGE}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<circle cx="{f(sx)}" cy="{f(sy)}" r="3" fill="{ORANGE}"/></svg>')


# ---------------------------------------------------------------- icons (24 grid, drawn at size)
_ICONS = {
    "check": '<path d="M5 12.5l4.2 4.2L19 7"/>',
    "check-circle": '<circle cx="12" cy="12" r="9"/><path d="M8 12.3l2.7 2.7L16 9.6"/>',
    "x": '<path d="M7 7l10 10M17 7L7 17"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
    "upright": '<path d="M8 16L16 8M9 8h7v7"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "send": '<path d="M5 12h13M13 6l6 6-6 6"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/>',
    "moon": '<path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z"/>',
    "rise": '<path d="M3 18h18M7.5 18a4.5 4.5 0 0 1 9 0M12 4v6M9 7l3-3 3 3"/>',
    "set": '<path d="M3 18h18M7.5 18a4.5 4.5 0 0 1 9 0M12 4v6M9 7l3 3 3-3"/>',
    "loop": '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4.5v4h-4"/>',
    "user": '<circle cx="12" cy="8.5" r="3.5"/><path d="M5 19.5c1.3-3.3 3.8-5 7-5s5.7 1.7 7 5"/>',
    "bank": '<path d="M3.5 9.5L12 4.5l8.5 5"/><path d="M5.5 10v7M10 10v7M14 10v7M18.5 10v7M3.5 19.5h17"/>',
    "doc": '<path d="M7 3.5h7l4 4v13H7z"/><path d="M14 3.5v4h4M9.5 12.5h6M9.5 16h6"/>',
    "chat": '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H10l-4 3.5v-3.5h0a2 2 0 0 1-1.5-2z"/>',
    "phone": '<path d="M6 4h3l1.5 4-2 1.3a10 10 0 0 0 6.2 6.2l1.3-2 4 1.5v3a2 2 0 0 1-2 2A15.5 15.5 0 0 1 4 6a2 2 0 0 1 2-2z"/>',
    "close": '<path d="M7 7l10 10M17 7L7 17"/>',
    "pointer": None,
}


def icon(name, color=NAVY, size=24, width=None):
    if name == "pointer":
        s = size / 24
        d = "M5 3l13 7.5-5.6 1.4L15.6 19l-2.6 1.3-3.2-7.1L5 17z"
        pts = [float(x) * s for x in re.findall(r"-?\d+(?:\.\d+)?", d)]
        it = iter(pts)
        p = f"M{next(it):.1f} {next(it):.1f}" + "".join(f"L{a:.1f} {b:.1f}" for a, b in zip(it, it)) + "Z"
        return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true">'
                f'<path d="{p}" fill="#FFFFFF" stroke="{NAVY}" stroke-width="1.2" stroke-linejoin="round"/></svg>')
    body = _ICONS[name]
    s = size / 24
    w = width if width is not None else 1.6
    if s != 1:
        body = _scale_icon(body, s)
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true" fill="none" stroke="{color}" '
            f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


def _scale_icon(body, s):
    """Scale the simple icon paths above (absolute + relative commands, circles) so no viewBox scaling is needed."""
    def num(m):
        return f"{float(m.group(0)) * s:.2f}"

    def scale_attr(m):
        return f'{m.group(1)}="{float(m.group(2)) * s:.2f}"'

    body = re.sub(r'\b(cx|cy|r)="([\d.]+)"', scale_attr, body)

    def scale_d(m):
        d = m.group(1)
        out, i = [], 0
        tokens = re.findall(r"[A-Za-z]|-?\d*\.?\d+", d)
        cmd = None
        argi = 0
        for t in tokens:
            if t.isalpha():
                cmd = t
                argi = 0
                out.append(t)
                continue
            v = float(t)
            if cmd in ("A", "a"):  # rx ry rot large sweep x y
                k = argi % 7
                if k in (2, 3, 4):
                    out.append(t)
                else:
                    out.append(f"{v * s:.2f}")
            else:
                out.append(f"{v * s:.2f}")
            argi += 1
        return 'd="' + " ".join(out) + '"'

    return re.sub(r'd="([^"]+)"', scale_d, body)


# ---------------------------------------------------------------- land mask + projections
_mask = Image.open(ROOT / "design/hero-sunrise/data/land-mask.png").convert("L")
MW, MH = _mask.size
_px = _mask.load()
LAT_TOP, LAT_BOTTOM = 80, -60


def land(lat, lon):
    if lat > LAT_TOP or lat < LAT_BOTTOM:
        return False
    x = int((lon + 180) / 360 * MW) % MW
    y = min(MH - 1, int((LAT_TOP - lat) / (LAT_TOP - LAT_BOTTOM) * MH))
    return _px[x, y] > 127


def dot(x, y, r):
    return f"M{x - r:.1f} {y:.1f}a{r} {r} 0 1 0 {2 * r:.2f} 0a{r} {r} 0 1 0 {-2 * r:.2f} 0"


class Globe:
    """Orthographic globe: centre (cx, cy), radius R, facing (lat_c, lon_c)."""

    def __init__(self, cx, cy, R, lat_c, lon_c):
        self.cx, self.cy, self.R = cx, cy, R
        self.pc, self.lc = math.radians(lat_c), math.radians(lon_c)

    def project(self, lat, lon):
        p, d = math.radians(lat), math.radians(lon) - self.lc
        x = self.cx + self.R * math.cos(p) * math.sin(d)
        y = self.cy - self.R * (math.sin(p) * math.cos(self.pc) - math.cos(p) * math.sin(self.pc) * math.cos(d))
        z = math.sin(p) * math.sin(self.pc) + math.cos(p) * math.cos(self.pc) * math.cos(d)
        return x, y, z

    def dots(self, step, frame, r, bins=1, key=None, min_z=0.02):
        """Land dots inside frame (x0, y0, w, h), returned as `bins` path strings (frame coords).
        key(x, y, z) -> 0..1 picks the bin (e.g. brightness)."""
        x0, y0, w, h = frame
        out = [[] for _ in range(bins)]
        lat = LAT_TOP
        while lat >= LAT_BOTTOM:
            lstep = step / max(0.2, math.cos(math.radians(lat)))
            lon = -180.0
            while lon < 180:
                if land(lat, lon):
                    x, y, z = self.project(lat, lon)
                    if z > min_z and x0 - r <= x <= x0 + w + r and y0 - r <= y <= y0 + h + r:
                        b = 0 if bins == 1 else min(bins - 1, int(key(x, y, z) * bins))
                        out[b].append(dot(x - x0, y - y0, r))
                lon += lstep
            lat -= step
        return ["".join(p) for p in out]


class Flat:
    """Equirectangular window lon0..lon1, lat0 (top)..lat1 (bottom) mapped to w x h."""

    def __init__(self, lon0, lon1, lat0, lat1, w, h):
        self.lon0, self.lon1, self.lat0, self.lat1, self.w, self.h = lon0, lon1, lat0, lat1, w, h

    def project(self, lat, lon):
        return ((lon - self.lon0) / (self.lon1 - self.lon0) * self.w, (self.lat0 - lat) / (self.lat0 - self.lat1) * self.h)

    def dots(self, pitch, r, keep=None):
        out = []
        cols = int(self.w / pitch)
        rows = int(self.h / pitch)
        for j in range(rows + 1):
            for i in range(cols + 1):
                x, y = i * pitch + pitch / 2, j * pitch + pitch / 2
                lon = self.lon0 + x / self.w * (self.lon1 - self.lon0)
                lat = self.lat0 - y / self.h * (self.lat0 - self.lat1)
                if land(lat, lon) and (keep is None or keep(x, y)):
                    out.append(dot(x, y, r))
        return "".join(out)


KL, DUBAI, PERTH = (3.14, 101.69), (25.2, 55.27), (-31.95, 115.86)
