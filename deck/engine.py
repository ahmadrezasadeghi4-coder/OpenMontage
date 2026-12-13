"""Editorial deck engine: one slide spec -> vector PDF and editable PPTX.

Canvas is 960 x 540 pt  (13.333 x 7.5 in, 16:9).
Every element is described once, then rendered twice:
  * render_pdf  -> true vector PDF, Vazirmatn embedded, correct RTL shaping
  * render_pptx -> native PowerPoint shapes/text boxes, editable, RTL paragraphs
"""
from __future__ import annotations

import os
import copy
import re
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
    meta: dict = field(default_factory=dict)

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
def render_pptx(slides, path, transition=True, standalone=False):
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
    # python-pptx leaves type="screen4x3" on sldSz; PowerPoint then reports the
    # deck as 4:3 in Slide Size even though cx/cy are 16:9.
    prs.part._element.find(qn("p:sldSz")).set("type", "screen16x9")
    _patch_theme_fonts(prs)          # slide theme (theme1)
    _patch_theme_fonts_all(prs)      # every other theme part (notes etc.)
    blank = prs.slide_layouts[6]

    for idx, sl in enumerate(slides, start=1):
        s = prs.slides.add_slide(blank)
        # name the slide: shown in the sorter tooltip and Slide Properties
        _title = sl.meta.get("title") if hasattr(sl, "meta") else None
        if standalone:
            _nm = _title or ("%02d" % idx)     # single-slide export: real title
        else:
            _nm = ("%02d — %s" % (idx, _title)) if _title else "%02d" % idx
        s.element.set("name", _nm)
        # cSld carries the name PowerPoint shows in Slide Properties/Selection
        _csld = s.element.find(qn("p:cSld"))
        if _csld is not None:
            _csld.set("name", _nm)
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
                # RTL column so PowerPoint/Word wrap Persian from the right edge
                _bodyPr = tf._txBody.find(qn("a:bodyPr"))
                if _bodyPr is not None:
                    _bodyPr.set("rtlCol", "1" if el["align"] != "left" else "0")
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
                        rPr.set("dirty", "0")
                        # complex-script face: without this PowerPoint renders
                        # Persian with the theme's Arab font (Times New Roman)
                        cs = etree.SubElement(rPr, qn("a:cs"))
                        cs.set("typeface", "Vazirmatn")
        # speaker notes (Persian: needs RTL paragraphs, not just text)
        if sl.notes:
            ntf = s.notes_slide.notes_text_frame
            ntf.text = sl.notes
            for np_ in ntf.paragraphs:
                np_._p.get_or_add_pPr().set("rtl", "1")
                for nr in np_.runs:
                    nr.font.name = "Vazirmatn"
                    _rPr = nr._r.get_or_add_rPr()
                    _rPr.set("lang", "fa-IR")
                    if _rPr.find(qn("a:cs")) is None:
                        _cs = etree.SubElement(_rPr, qn("a:cs"))
                        _cs.set("typeface", "Vazirmatn")
        # morph transition
        if transition and sl.transition:
            _add_morph(s)
    prs.save(path)
    _embed_fonts(path)



def _patch_theme_fonts(prs):
    """Make Vazirmatn the Latin *and* complex-script face of the theme.

    PowerPoint picks the <a:cs> typeface for Arabic-script runs; the default
    theme maps Arab -> Times New Roman, which is why unpatched decks show
    Persian in a serif fallback while the Latin labels look right.
    """
    from pptx.oxml.ns import qn
    from lxml import etree
    theme_part = None
    for rel in prs.slide_masters[0].part.rels.values():
        if "theme" in rel.reltype:
            theme_part = rel.target_part
            break
    if theme_part is None:
        return
    root = etree.fromstring(theme_part.blob)
    scheme = root.find(".//" + qn("a:fontScheme"))
    if scheme is None:
        return
    for tag in ("a:majorFont", "a:minorFont"):
        f = scheme.find(qn(tag))
        if f is None:
            continue
        for tag2 in ("a:latin", "a:cs", "a:ea"):
            node = f.find(qn(tag2))
            if node is not None:
                node.set("typeface", "Vazirmatn")
        for node in f.findall(qn("a:font")):
            if node.get("script") in ("Arab", "Hebr"):
                node.set("typeface", "Vazirmatn")
    theme_part._blob = etree.tostring(root, xml_declaration=True,
                                      encoding="UTF-8", standalone=True)


def _patch_theme_fonts_all(prs):
    """Same font patch for every other theme part (notes master, handout)."""
    from pptx.oxml.ns import qn
    from lxml import etree
    seen = set()
    for part in prs.part.package.iter_parts():
        if id(part) in seen:
            continue
        seen.add(id(part))
        if "theme" not in str(getattr(part, "partname", "")):
            continue
        root = etree.fromstring(part.blob)
        scheme = root.find(".//" + qn("a:fontScheme"))
        if scheme is None:
            continue
        for tag in ("a:majorFont", "a:minorFont"):
            f = scheme.find(qn(tag))
            if f is None:
                continue
            for tag2 in ("a:latin", "a:cs", "a:ea"):
                node = f.find(qn(tag2))
                if node is not None:
                    node.set("typeface", "Vazirmatn")
            for node in f.findall(qn("a:font")):
                if node.get("script") in ("Arab", "Hebr"):
                    node.set("typeface", "Vazirmatn")
        part._blob = etree.tostring(root, xml_declaration=True,
                                    encoding="UTF-8", standalone=True)


def _eot_wrap(ttf_bytes):
    """Wrap a TTF in an uncompressed Embedded OpenType (EOT) header.

    PowerPoint ignores a raw TTF in ppt/fonts/*.fntdata without a warning; the
    format it reads is EOT version 0x00020001 with Flags = 0 (no MTX
    compression, no XOR). Column layout per the W3C EOT submission.
    """
    from fontTools.ttLib import TTFont
    import io
    import struct

    f = TTFont(io.BytesIO(ttf_bytes))
    os2, head, name = f["OS/2"], f["head"], f["name"]
    panose = getattr(os2, "panose", None)
    panose_bytes = bytes(panose.__dict__.values()) if panose is not None else b"\0" * 10
    panose_bytes = (panose_bytes + b"\0" * 10)[:10]
    italic = 1 if head.macStyle & 0x02 else 0

    def u16(v):
        return struct.pack("<H", int(v) & 0xFFFF)

    def u32(v):
        return struct.pack("<I", int(v) & 0xFFFFFFFF)

    def utf16z(txt):
        if not txt:
            return u16(0)
        data = txt.encode("utf-16-le")
        return u16(len(txt)) + data + u16(0)

    body = b""
    body += u32(len(ttf_bytes))                  # FontDataSize
    body += u32(0x00020001)                      # Version 2.1
    body += u32(0)                               # Flags: uncompressed, no XOR
    body += panose_bytes                         # Panose (10)
    body += bytes([1])                           # Charset: DEFAULT_CHARSET
    body += bytes([italic])                      # Italic
    body += u32(os2.usWeightClass)               # Weight
    body += u16(os2.fsType)                      # fsType
    body += u16(0x504C)                          # MagicNumber
    body += u32(os2.ulUnicodeRange1)
    body += u32(os2.ulUnicodeRange2)
    body += u32(os2.ulUnicodeRange3)
    body += u32(os2.ulUnicodeRange4)
    body += u32(os2.ulCodePageRange1)
    body += u32(os2.ulCodePageRange2)
    body += u32(head.checkSumAdjustment)
    body += u32(0) + u32(0) + u32(0) + u32(0)     # Reserved1..4
    body += u16(0)                               # Padding1
    body += utf16z(name.getDebugName(1))         # FamilyName
    body += u16(0)                               # Padding2
    body += utf16z(name.getDebugName(2) or "")   # StyleName
    body += u16(0)                               # Padding3
    body += utf16z(name.getDebugName(5) or "")   # VersionName
    body += u16(0)                               # Padding4
    body += utf16z(name.getDebugName(4) or "")   # FullName
    body += u16(0)                               # Padding5
    body += u16(0)                               # RootStringSize
    body += ttf_bytes
    return struct.pack("<I", len(body) + 4) + body


def _embed_fonts(path, families=None):
    """Embed the Vazirmatn faces in the PPTX so PowerPoint renders Persian
    even on machines where the font is not installed.

    One <p:embeddedFont> per typeface, with regular/bold as children (the
    format allows exactly that shape; two blocks for one typeface make
    PowerPoint "repair" the file).
    """
    import zipfile
    import tempfile
    import shutil

    if families is None:
        families = [("Vazirmatn",
                     [("regular", "Vazirmatn-Regular.ttf"),
                      ("bold", "Vazirmatn-Bold.ttf")])]
    fdir = os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), "assets", "fonts")

    zin = zipfile.ZipFile(path, "r")
    names = zin.namelist()
    cache = {n: zin.read(n) for n in names}
    zin.close()

    extra, rels, entries, n_font = {}, [], [], 0
    for fam, styles in families:
        parts = []
        for kind, fn in styles:
            src = os.path.join(fdir, fn)
            if not os.path.exists(src):
                continue
            n_font += 1
            part = "ppt/fonts/font%d.fntdata" % n_font
            rid = "rIdFont%d" % n_font
            extra[part] = _eot_wrap(open(src, "rb").read())
            rels.append(
                '<Relationship Id="%s" Type="http://schemas.openxmlformats.org'
                '/officeDocument/2006/relationships/font" Target="%s"/>'
                % (rid, part.replace("ppt/", "")))
            parts.append('<p:%s r:id="%s"/>' % (kind, rid))
        if parts:
            entries.append(
                '<p:embeddedFont><p:font typeface="%s" pitchFamily="34" '
                'charset="178"/>%s</p:embeddedFont>' % (fam, "".join(parts)))
    if not entries:
        return False

    pres = cache["ppt/presentation.xml"].decode("utf-8")
    block = "<p:embeddedFontLst>%s</p:embeddedFontLst>" % "".join(entries)
    # CT_Presentation order: sldMasterIdLst, notesMasterIdLst, handoutMasterIdLst,
    # sldIdLst, sldSz, notesSz, smartTags, embeddedFontLst, custShowLst, ...
    # (embeddedFontLst goes AFTER notesSz, not before sldSz)
    if "<p:embeddedFontLst>" in pres:
        pres = re.sub(r"<p:embeddedFontLst>.*?</p:embeddedFontLst>", block,
                      pres, flags=re.S)
    else:
        i = pres.index("<p:notesSz")
        j = pres.index(">", pres.index("/>", i) - 1) if "/>" in pres[i:pres.index(">", i)] else pres.index(">", i)
        j = pres.index("<p:notesSz")
        j = pres.index("/>", j) + 2
        pres = pres[:j] + block + pres[j:]
    pres = re.sub(r'saveSubsetFonts="[01]"', 'saveSubsetFonts="0"', pres)
    if "embedTrueTypeFonts=" not in pres:
        pres = pres.replace("<p:presentation ",
                            '<p:presentation embedTrueTypeFonts="1" ', 1)
    cache["ppt/presentation.xml"] = pres.encode("utf-8")

    prels = cache["ppt/_rels/presentation.xml.rels"].decode("utf-8")
    cache["ppt/_rels/presentation.xml.rels"] = prels.replace(
        "</Relationships>", "".join(rels) + "</Relationships>").encode("utf-8")

    ct = cache["[Content_Types].xml"].decode("utf-8")
    if 'Extension="fntdata"' not in ct:
        ct = ct.replace(
            "</Types>", '<Default Extension="fntdata" ContentType='
                        '"application/x-fontdata"/></Types>')
    cache["[Content_Types].xml"] = ct.encode("utf-8")

    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for n in names:
            zout.writestr(n, cache[n])
        for n, data in extra.items():
            zout.writestr(n, data)
    shutil.move(tmp, path)
    return True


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
