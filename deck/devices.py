"""Shared visual devices: page furniture and small primitives."""
from __future__ import annotations

import json
import os

from engine import (W, H, NAVY, NAVY2, INK, IVORY, PAPER, TEAL, TEAL_L, GOLD,
                    GOLD_L, RED, GREY, GREY_T, rect, text, line, circle, poly)

WORLD = "/tmp/world.geo.json-master/countries.geo.json"


# ------------------------------------------------------------------ furniture
def topbar(label, dark=False, rule=True):
    """Thin navy bar + small gold caps label, mirrors the original identity."""
    els = [rect(0, 0, W, 7, fill=GOLD if dark else NAVY)]
    if label:
        els.append(text(38, 26, 520, 16, s=label, size=9.5,
                        color=GOLD_L if dark else GOLD, weight="bold",
                        align="left", lh=1.0))
    if rule:
        els.append(line(34, 48, W - 34, 48,
                        color="#FFFFFF" if dark else GREY, sw=0.6,
                        op=0.45 if dark else 1))
    return els


def title(s, x, w, y=62, size=32, color=INK, h=52, align="right", weight="extrabold"):
    return text(x, y, w, h, s=s, size=size, color=color, weight=weight,
                align=align, lh=1.18)


def kicker(s, x_right, y, w=326, color=GOLD, align="right"):
    """Small gold caps label; x_right is the RIGHT edge (RTL page)."""
    return text(x_right - w, y, w, 14, s=s, size=9.5, color=color,
                weight="bold", align=align, lh=1.0)


def rule_under(x, y, w, color=GOLD, sw=2.4):
    return line(x, y, x - w, y, color=color, sw=sw)


def source(s, dark=False):
    return text(34, H - 26, W - 150, 14, s=s, size=7.4,
                color="#8E97A3" if not dark else "#7E8794", align="right",
                lh=1.0)


def chip(x, y, w, h, label, fill=TEAL, color=PAPER, size=9, bold=True):
    return [rect(x, y, w, h, fill=fill, radius_px=h / 2),
            text(x + 8, y + h / 2 - 7, w - 16, 14, s=label, size=size,
                 color=color, weight="bold" if bold else "regular",
                 align="center", lh=1.0)]


def statnum(x, y, w, s, size=54, color=GOLD, align="right", h=None):
    return text(x, y, w, h or size * 1.35, s=s, size=size, color=color,
                weight="black", align=align, lh=1.0)


def hair(x1, y, x2, color=GREY, sw=0.7, op=1):
    return line(x1, y, x2, y, color=color, sw=sw, op=op)


def bullet_dot(cx, cy, r=3.2, color=GOLD):
    return circle(cx, cy, r, fill=color)


def arrow_h(x_left, x_right, y, color=GOLD, sw=1.6, head=7):
    """Horizontal arrow drawn as a line plus a triangular head at the right."""
    return [
        line(x_left, y, x_right - head, y, color=color, sw=sw),
        poly([(x_right, y), (x_right - head, y - head * 0.55),
              (x_right - head, y + head * 0.55)], fill=color),
    ]


# ------------------------------------------------------------------ world map
def _load_geo():
    with open(WORLD) as f:
        return json.load(f)


_GEO = None


def project(lon, lat, box, lon0, lon1, lat0, lat1):
    x0, y0, x1, y1 = box
    x = x0 + (lon - lon0) / (lon1 - lon0) * (x1 - x0)
    y = y0 + (lat1 - lat) / (lat1 - lat0) * (y1 - y0)
    return x, y


def map_png(box, bg, path, lon0=36, lon1=72, lat0=20, lat1=46,
            highlight=("IRN",), fill="#22354E", hi_fill=GOLD,
            stroke="#1B2B40", sw=0.45, zoom=4.0):
    """Render the country polygons to a PNG (rasterised vector art)."""
    import pymupdf as fitz
    from engine import hex_rgb
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    doc = fitz.open()
    page = doc.new_page(width=w, height=h)
    page.draw_rect(fitz.Rect(0, 0, w, h), color=None, fill=hex_rgb(bg))
    els, _ = region_map((0, 0, w, h), lon0, lon1, lat0, lat1, highlight,
                        fill, hi_fill, stroke, sw)
    for e in els:
        pts = [fitz.Point(px, py) for px, py in e["pts"]]
        page.draw_polyline(pts + [pts[0]],
                           color=hex_rgb(e["stroke"]) if e["stroke"] else None,
                           fill=hex_rgb(e["fill"]), width=e["sw"])
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
    pix.save(path)
    doc.close()
    return path


def region_map(box, lon0=36, lon1=72, lat0=20, lat1=46,
               highlight=("IRN",), fill="#22354E", hi_fill=GOLD,
               stroke="#0D1B2E", sw=0.5, water=None):
    """Return (elements, project_fn) for a rectangular lon/lat window."""
    global _GEO
    if _GEO is None:
        _GEO = _load_geo()
    els = []
    proj = lambda lon, lat: project(lon, lat, box, lon0, lon1, lat0, lat1)
    for feat in _GEO["features"]:
        gid = feat.get("id")
        geom = feat["geometry"]
        if geom["type"] == "Polygon":
            polys = [geom["coordinates"]]
        elif geom["type"] == "MultiPolygon":
            polys = geom["coordinates"]
        else:
            continue
        col = hi_fill if gid in highlight else fill
        for polyg in polys:
            ring = polyg[0]
            pts = [proj(c[0], c[1]) for c in ring]
            # cheap cull: skip rings far outside the window
            if max(p[0] for p in pts) < box[0] - 40 or \
               min(p[0] for p in pts) > box[2] + 40 or \
               max(p[1] for p in pts) < box[1] - 40 or \
               min(p[1] for p in pts) > box[3] + 40:
                continue
            els.append(poly(pts, fill=col, stroke=stroke, sw=sw))
    return els, proj
