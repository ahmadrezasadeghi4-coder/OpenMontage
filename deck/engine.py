"""Editorial deck engine: one slide spec -> vector PDF and editable PPTX.

Canvas is 960 x 540 pt  (13.333 x 7.5 in, 16:9).
Every element is described once, then rendered twice:
  * render_pdf  -> true vector PDF, Vazirmatn embedded, correct RTL shaping
  * render_pptx -> native PowerPoint shapes/text boxes, editable, RTL paragraphs
"""
from __future__ import annotations

import os
import copy
from dataclasses import dataclass, field

import pymupdf as fitz
from PIL import Image, ImageOps

W, H = 960.0, 540.0
BG_PHOTO = os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "assets", "deck", "cover_port.jpg")
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
FONT_DIR = os.environ.get(
    "VAZIR_DIR",
    os.path.join(_ROOT, "assets", "fonts")
    if os.path.isdir(os.path.join(_ROOT, "assets", "fonts"))
    else "/tmp/vazirmatn-master/fonts/ttf",
)
FONTS = {
    "regular": f"{FONT_DIR}/Vazirmatn-Regular.ttf",
    "medium": f"{FONT_DIR}/Vazirmatn-Medium.ttf",
    "semibold": f"{FONT_DIR}/Vazirmatn-SemiBold.ttf",
    "bold": f"{FONT_DIR}/Vazirmatn-Bold.ttf",
    "extrabold": f"{FONT_DIR}/Vazirmatn-ExtraBold.ttf",
    "black": f"{FONT_DIR}/Vazirmatn-Black.ttf",
}
FACE = {
    "regular": "vzr",
    "medium": "vzm",
    "semibold": "vzs",
    "bold": "vzb",
    "extrabold": "vzx",
    "black": "vzk",
}

# ---------------------------------------------------------------- palette
NAVY = "#0D1B2E"
NAVY2 = "#16273F"
INK = "#1B2A3D"
IVORY = "#F7F3EE"
PAPER = "#FFFFFF"
TEAL = "#0E7288"
TEAL_L = "#4FA3B5"
GOLD = "#C39A5A"
GOLD_L = "#E3C48D"
RED = "#A3342B"
GREY = "#DCD8D1"
GREY_T = "#6E7784"


def hex_rgb(c: str, a: float = 1.0):
    c = c.lstrip("#")
    return (int(c[0:2], 16) / 255, int(c[2:4], 16) / 255, int(c[4:6], 16) / 255)


# ---------------------------------------------------------------- elements
def rect(x, y, w, h, fill=PAPER, r=0.0, stroke=None, sw=1, op=1.0, radius_px=None):
    return dict(t="rect", x=x, y=y, w=w, h=h, fill=fill, r=r, stroke=stroke,
                sw=sw, op=op, radius_px=radius_px)


def text(x, y, w, h, s=None, runs=None, size=18, color=INK, weight="regular",
         align="right", lh=1.5, anchor="top", op=1.0, spacing=0):
    return dict(t="text", x=x, y=y, w=w, h=h, s=s, runs=runs, size=size,
                color=color, weight=weight, align=align, lh=lh,
                anchor=anchor, op=op, spacing=spacing)


def img(path, x, y, w, h, mode="cover", focus=(0.5, 0.5), op=1.0, radius_px=None):
    return dict(t="img", path=path, x=x, y=y, w=w, h=h, mode=mode,
                focus=focus, op=op, radius_px=radius_px)


def line(x1, y1, x2, y2, color=GOLD, sw=1.0, op=1.0, dash=None):
    return dict(t="line", x1=x1, y1=y1, x2=x2, y2=y2, color=color, sw=sw,
                op=op, dash=dash)


def poly(pts, fill=NAVY, op=1.0, stroke=None, sw=1.0):
    return dict(t="poly", pts=pts, fill=fill, op=op, stroke=stroke, sw=sw)


def circle(cx, cy, r, fill=TEAL, op=1.0, stroke=None, sw=1.0):
    return dict(t="circle", cx=cx, cy=cy, r=r, fill=fill, op=op,
                stroke=stroke, sw=sw)




@dataclass
class Slide:
    sid: str
    bg: str
    els: list = field(default_factory=list)
    notes: str = ""
    transition: bool = True

    def add(self, *els):
        for e in els:
            if isinstance(e, list):
                self.els.extend(e)
            else:
                self.els.append(e)
        return self


# ---------------------------------------------------------------- helpers
def para_html(blocks, default_color, default_size, default_weight, lh, align):
    """blocks: list of paragraphs; every paragraph is a list of runs."""
    out = []
    for blocks_i, runs in enumerate(blocks):
        spans = []
        for r in runs:
            if isinstance(r, str):
                r = {"t": r}
            t = (r.get("t", "")
                 .replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
            face = FACE[r.get("weight", default_weight)]
            size = (r.get("size", default_size))
            color = r.get("color", default_color)
            style = (f"font-family:{face};font-size:{size*4/3:.3f}px;"
                     f"color:{color};")
            spans.append(f'<span style="{style}">{t}</span>')
        out.append(f'<div class="p">{ "".join(spans) }</div>')
    return "".join(out)


def css_base(lh, align):
    return (f"@font-face{{font-family:vzr;src:url(Vazirmatn-Regular.ttf);}}"
            f"@font-face{{font-family:vzm;src:url(Vazirmatn-Medium.ttf);}}"
            f"@font-face{{font-family:vzs;src:url(Vazirmatn-SemiBold.ttf);}}"
            f"@font-face{{font-family:vzb;src:url(Vazirmatn-Bold.ttf);}}"
            f"@font-face{{font-family:vzx;src:url(Vazirmatn-ExtraBold.ttf);}}"
            f"@font-face{{font-family:vzk;src:url(Vazirmatn-Black.ttf);}}"
            f"*{{font-family:vzr;direction:rtl;text-align:{align};"
            f"line-height:{lh};margin:0;padding:0;}}"
            f"div.p{{margin:0;padding:0;}}")


# ---------------------------------------------------------------- images
_IMG_CACHE = {}


def prep_image(path, w_pt, h_pt, mode="cover", focus=(0.5, 0.5)):
    """Crop/resize to the target aspect (at ~2.8x pt for print sharpness)."""
    key = (os.path.abspath(path), round(w_pt), round(h_pt), mode, focus)
    if key in _IMG_CACHE:
        return _IMG_CACHE[key]
    im = Image.open(path).convert("RGB")
    tw, th = max(24, int(w_pt * 2.9)), max(24, int(h_pt * 2.9))
    if mode == "cover":
        im = ImageOps.fit(im, (tw, th), method=Image.LANCZOS,
                          centering=(focus[0], focus[1]))
    elif mode == "contain":
        im.thumbnail((tw, th), Image.LANCZOS)
    else:
        im = im.resize((tw, th), Image.LANCZOS)
    tmp = f"/tmp/_img_{abs(hash(key)) % (10**9)}.jpg"
    im.save(tmp, quality=90, optimize=True)
    _IMG_CACHE[key] = tmp
    return tmp


def _blocks(el):
    """Normalise a text element into a list of paragraphs of runs."""
    if el.get("runs") is not None:
        out = []
        for para in el["runs"]:
            if isinstance(para, str):
                para = [para]
            out.append([r if not isinstance(r, str) else {"t": r} for r in para])
        return out
    txt = el.get("s") or ""
    return [[{"t": line}] for line in txt.split("\n")]


# ---------------------------------------------------------------- PDF
class Pdf:
    def __init__(self):
        self.doc = fitz.open()
        self.archive = fitz.Archive(FONT_DIR)
        self.scratch = fitz.open()
        self.sp = self.scratch.new_page(width=W, height=H)
        self.warnings = []

    # --- measurement -------------------------------------------------
    def measure(self, html, css, rect_):
        r = fitz.Rect(*rect_)
        res = self.sp.insert_htmlbox(r, html, css=css, archive=self.archive,
                                    scale_low=1)
        spare = res[0]
        return spare

    def render_text(self, el, page):
        blocks = _blocks(el)
        html = para_html(blocks, el["color"], el["size"], el["weight"],
                         el["lh"], el["align"])
        css = css_base(el["lh"], el["align"])
        x, y, w, h = el["x"], el["y"], el["w"], el["h"]
        BIG = 3000.0
        tmp = self.scratch.new_page(width=w + 4, height=BIG)
        tmp.insert_htmlbox(fitz.Rect(0, 0, w, BIG), html, css=css,
                           archive=self.archive, scale_low=1)
        bl = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
        text_h = max([b["bbox"][3] for b in bl] + [0])
        # the htmlbox needs room for the full line box (leading included),
        # not just the glyph extent - so keep a few points of slack
        fit_h = text_h + max(6.0, el["size"] * 0.45)
        self.scratch.delete_page(-1)
        if not text_h:
            text_h = h
        if el["anchor"] == "middle":
            y2 = y + (h - text_h) / 2
        elif el["anchor"] == "bottom":
            y2 = y + h - text_h
        else:
            y2 = y
        res = None
        for pad in (0.0, 4.0, 9.0, 16.0):
            res = page.insert_htmlbox(
                fitz.Rect(x, y2, x + w, y2 + fit_h + pad), html, css=css,
                archive=self.archive, scale_low=1, opacity=el["op"])
            if res[0] >= 0:
                break
        if res[0] < 0:
            self.warnings.append(f"NOTEXT :: {html[:70]}")
        if res[1] < 0.999:
            self.warnings.append(f"SHRINK {res[1]:.2f} :: {html[:60]}")
        el["_h"] = text_h
        if y2 + text_h > H - 16 or y2 < 14 or x + w > W - 6:
            self.warnings.append(f"OUTSIDE y={y2:.0f} h={text_h:.0f} :: {html[:60]}")
        return text_h

    def render(self, slide: Slide, idx: int):
        page = self.doc.new_page(width=W, height=H)
        page.draw_rect(fitz.Rect(0, 0, W, H), color=None,
                       fill=hex_rgb(slide.bg))
        for el in slide.els:
            t = el["t"]
            if t == "rect":
                rad = el["radius_px"]
                if rad is None:
                    rad = (el["r"] or 0) * min(el["w"], el["h"])
                rr = fitz.Rect(el["x"], el["y"], el["x"] + el["w"],
                               el["y"] + el["h"])
                kw = dict(color=hex_rgb(el["stroke"]) if el["stroke"] else None,
                          fill=hex_rgb(el["fill"]) if el["fill"] else None,
                          width=el["sw"], fill_opacity=el["op"])
                if rad and rad > 0.4:
                    kw["radius"] = min(0.49, rad / min(el["w"], el["h"]))
                page.draw_rect(rr, **kw)
            elif t == "circle":
                cx, cy, r = el["cx"], el["cy"], el["r"]
                page.draw_circle(fitz.Point(cx, cy), r,
                                 color=hex_rgb(el["stroke"]) if el["stroke"] else None,
                                 fill=hex_rgb(el["fill"]) if el["fill"] else None,
                                 width=el["sw"], fill_opacity=el["op"])
            elif t == "line":
                page.draw_line(fitz.Point(el["x1"], el["y1"]),
                               fitz.Point(el["x2"], el["y2"]),
                               color=hex_rgb(el["color"]), width=el["sw"],
                               stroke_opacity=el["op"],
                               dashes=el["dash"])
            elif t == "poly":
                pts = [fitz.Point(*p) for p in el["pts"]]
                page.draw_polyline(pts + [pts[0]],
                                   color=hex_rgb(el["stroke"]) if el["stroke"] else None,
                                   fill=hex_rgb(el["fill"]) if el["fill"] else None,
                                   width=el["sw"], fill_opacity=el["op"])
            elif t == "img":
                p = prep_image(el["path"], el["w"], el["h"], el["mode"],
                               el["focus"])
                rr = fitz.Rect(el["x"], el["y"], el["x"] + el["w"],
                               el["y"] + el["h"])
                page.insert_image(rr, filename=p, keep_proportion=False,
                                  overlay=True)
            elif t == "text":
                self.render_text(el, page)
        page.insert_text((W - 26, H - 12), f"{idx:02d}", fontname="helv",
                         fontsize=7, color=hex_rgb("#9AA3AE"), render_mode=3)
        if slide.notes:
            pass
        return page

    def save(self, path):
        self.doc.save(path, garbage=4, deflate=True, clean=True)


# ---------------------------------------------------------------- PPTX
def render_pptx(slides, path, transition=True):
    from pptx import Presentation
    from pptx.util import Emu, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.oxml.ns import qn
    import lxml.etree as etree

    EMU = 12700  # per pt

    def E(v):
        return Emu(int(round(v * EMU)))

    def C(h):
        h = h.lstrip("#")
        return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

    prs = Presentation()
    prs.slide_width = E(W)
    prs.slide_height = E(H)
    blank = prs.slide_layouts[6]

    for idx, sl in enumerate(slides, start=1):
        s = prs.slides.add_slide(blank)
        bg = s.background.fill
        bg.solid()
        bg.fore_color.rgb = C(sl.bg)
        for el in sl.els:
            t = el["t"]
            if t == "rect":
                rad = el["radius_px"]
                if rad is None:
                    rad = (el["r"] or 0) * min(el["w"], el["h"])
                shp_type = MSO_SHAPE.ROUNDED_RECTANGLE if rad > 0.6 else MSO_SHAPE.RECTANGLE
                shp = s.shapes.add_shape(shp_type, E(el["x"]), E(el["y"]),
                                         E(el["w"]), E(el["h"]))
                if rad > 0.6:
                    frac = min(0.5, rad / max(1.0, min(el["w"], el["h"])))
                    shp.adjustments[0] = frac
                if el["fill"]:
                    shp.fill.solid()
                    shp.fill.fore_color.rgb = C(el["fill"])
                else:
                    shp.fill.background()
                if el["stroke"]:
                    shp.line.color.rgb = C(el["stroke"])
                    shp.line.width = Pt(el["sw"])
                else:
                    shp.line.fill.background()
                shp.shadow.inherit = False
                _strip_style(shp)
                if el["op"] < 1:
                    _set_alpha(shp, el["op"])
            elif t == "circle":
                shp = s.shapes.add_shape(MSO_SHAPE.OVAL, E(el["cx"] - el["r"]),
                                         E(el["cy"] - el["r"]),
                                         E(2 * el["r"]), E(2 * el["r"]))
                if el["fill"]:
                    shp.fill.solid()
                    shp.fill.fore_color.rgb = C(el["fill"])
                else:
                    shp.fill.background()
                if el["stroke"]:
                    shp.line.color.rgb = C(el["stroke"])
                    shp.line.width = Pt(el["sw"])
                else:
                    shp.line.fill.background()
                shp.shadow.inherit = False
                _strip_style(shp)
            elif t == "line":
                conn = s.shapes.add_connector(1, E(el["x1"]), E(el["y1"]),
                                              E(el["x2"]), E(el["y2"]))
                conn.line.color.rgb = C(el["color"])
                conn.line.width = Pt(el["sw"])
                _strip_style(conn)
                if el["dash"]:
                    from pptx.enum.dml import MSO_LINE_DASH_STYLE
                    conn.line.dash_style = MSO_LINE_DASH_STYLE.DASH
            elif t == "poly":
                pts = el["pts"]
                ff = s.shapes.build_freeform(E(pts[0][0]), E(pts[0][1]),
                                             scale=1.0)
                ff.add_line_segments([(E(x), E(y)) for x, y in pts[1:]],
                                     close=True)
                shp = ff.convert_to_shape()
                shp.fill.solid()
                shp.fill.fore_color.rgb = C(el["fill"])
                if el["stroke"]:
                    shp.line.color.rgb = C(el["stroke"])
                    shp.line.width = Pt(el["sw"])
                else:
                    shp.line.fill.background()
                shp.shadow.inherit = False
                _strip_style(shp)
            elif t == "img":
                p = prep_image(el["path"], el["w"], el["h"], el["mode"],
                               el["focus"])
                s.shapes.add_picture(p, E(el["x"]), E(el["y"]), E(el["w"]),
                                     E(el["h"]))
            elif t == "text":
                blocks = _blocks(el)
                th = max(el["h"], el.get("_h", el["h"]), 0) + 2
                tb = s.shapes.add_textbox(E(el["x"]), E(el["y"]), E(el["w"]),
                                          E(th))
                tf = tb.text_frame
                tf.word_wrap = True
                tf.margin_left = 0
                tf.margin_right = 0
                tf.margin_top = 0
                tf.margin_bottom = 0
                from pptx.enum.text import MSO_AUTO_SIZE
                tf.auto_size = MSO_AUTO_SIZE.NONE
                tf.vertical_anchor = {"top": MSO_ANCHOR.TOP,
                                      "middle": MSO_ANCHOR.MIDDLE,
                                      "bottom": MSO_ANCHOR.BOTTOM}[el["anchor"]]
                first = True
                for runs in blocks:
                    p = tf.paragraphs[0] if first else tf.add_paragraph()
                    first = False
                    p.alignment = {"right": PP_ALIGN.RIGHT,
                                   "center": PP_ALIGN.CENTER,
                                   "left": PP_ALIGN.LEFT}[el["align"]]
                    _mx = max([r.get("size", el["size"]) for r in runs]
                              or [el["size"]])
                    p.line_spacing = Pt(_mx * el["lh"])
                    p.space_before = Pt(0)
                    p.space_after = Pt(el["spacing"])
                    pPr = p._p.get_or_add_pPr()
                    pPr.set("rtl", "1" if el["align"] != "left" else "0")
                    for r in runs:
                        if isinstance(r, str):
                            r = {"t": r}
                        run = p.add_run()
                        run.text = r.get("t", "")
                        f = run.font
                        f.size = Pt(r.get("size", el["size"]))
                        f.color.rgb = C(r.get("color", el["color"]))
                        w = r.get("weight", el["weight"])
                        f.bold = w in ("bold", "extrabold", "black")
                        f.name = "Vazirmatn"
                        rPr = run._r.get_or_add_rPr()
                        rPr.set("lang", "fa-IR")
                        rPr.set("altLang", "en-US")
        # speaker notes (Persian: needs RTL paragraphs, not just text)
        if sl.notes:
            ntf = s.notes_slide.notes_text_frame
            ntf.text = sl.notes
            for np_ in ntf.paragraphs:
                np_._p.get_or_add_pPr().set("rtl", "1")
                for nr in np_.runs:
                    nr.font.name = "Vazirmatn"
                    nr._r.get_or_add_rPr().set("lang", "fa-IR")
        # morph transition
        if transition and sl.transition:
            _add_morph(s)
    prs.save(path)



def _strip_style(shp):
    """Remove theme style reference so no shadow/outline is inherited."""
    from pptx.oxml.ns import qn
    sp = shp._element
    st = sp.find(qn("p:style"))
    if st is not None:
        sp.remove(st)

def _set_alpha(shp, op):
    from pptx.oxml.ns import qn
    import lxml.etree as etree
    sp = shp.fill._xPr
    solid = sp.find(qn("a:solidFill"))
    if solid is None:
        return
    clr = solid[0]
    alpha = etree.SubElement(clr, qn("a:alpha"))
    alpha.set("val", str(int(op * 100000)))


def _add_morph(slide):
    from pptx.oxml.ns import qn
    import lxml.etree as etree
    NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
    xml = (f'<p:transition xmlns:p="{NS}" spd="slow" advClick="1">'
           f'<p:morph option="byObject"/></p:transition>')
    el = etree.fromstring(xml)
    sld = slide.element
    clr = sld.find(qn("p:clrMapOvr"))
    if clr is not None:
        clr.addnext(el)
    else:
        sld.append(el)
