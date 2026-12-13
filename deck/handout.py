# -*- coding: utf-8 -*-
"""Typeset the written script (نوشتار ارائه) to PDF, matching the deck's design.

    python deck/handout.py
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pymupdf as fitz

import engine as E
import handout_text as T

W, H = 595.0, 842.0          # A4
ML, MR = 58.0, 52.0
TOP, BOT = 62.0, 62.0
CW = W - ML - MR

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))), "deliverables")

FONT_DIR = E.FONT_DIR
ARCH = fitz.Archive(FONT_DIR)

CSS_BASE = (
    f"@font-face{{font-family:vzr;src:url(Vazirmatn-Regular.ttf);}}"
    f"@font-face{{font-family:vzm;src:url(Vazirmatn-Medium.ttf);}}"
    f"@font-face{{font-family:vzs;src:url(Vazirmatn-SemiBold.ttf);}}"
    f"@font-face{{font-family:vzb;src:url(Vazirmatn-Bold.ttf);}}"
    f"@font-face{{font-family:vzx;src:url(Vazirmatn-ExtraBold.ttf);}}"
    f"@font-face{{font-family:vzk;src:url(Vazirmatn-Black.ttf);}}"
    "*{direction:rtl;margin:0;padding:0;}"
)

FACE_FILE = {
    "regular": "vzr", "medium": "vzm", "semibold": "vzs",
    "bold": "vzb", "extrabold": "vzx", "black": "vzk",
}


def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def mk(blocks, size=10.6, color=None, weight="regular", lh=2.0,
       align="justify"):
    """blocks: list of paragraphs; each paragraph = str or list of run dicts."""
    color = color or E.INK
    if isinstance(blocks, str):
        blocks = [blocks]
    out = []
    for para in blocks:
        runs = [para] if isinstance(para, str) else para
        spans = []
        for r in runs:
            if isinstance(r, str):
                r = {"t": r}
            face = FACE_FILE[r.get("weight", weight)]
            sz = r.get("size", size)
            col = r.get("color", color)
            spans.append(
                f'<span style="font-family:{face};font-size:{sz*4/3:.2f}px;'
                f'color:{col};">{esc(r.get("t", ""))}</span>')
        out.append(f'<div class="p">{"".join(spans)}</div>')
    return "".join(out)


def css(size=10.6, lh=2.0, align="justify", rtl=True):
    return (CSS_BASE +
            f"*{{font-family:vzr;font-size:{size*4/3:.2f}px;"
            f"line-height:{lh};text-align:{align};"
            f"direction:{'rtl' if rtl else 'ltr'};}}")


_FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_num(n):
    return str(n).translate(_FA)


def _scale_runs(lines, k):
    if k == 1.0:
        return lines
    out = []
    for para in lines:
        runs = [para] if isinstance(para, str) else para
        new = []
        for r in runs:
            r = {"t": r} if isinstance(r, str) else dict(r)
            if "size" in r:
                r["size"] = r["size"] * k
            new.append(r)
        out.append(new)
    return out


class Doc:
    def __init__(self, scales=None):
        self.scales = scales or {}
        self.scale = 1.0
        self.doc = fitz.open()
        self.scratch = fitz.open()
        self.page = None
        self.y = TOP
        self.page_no = 0
        self._next_kicker = None
        self.new_page(first=True)

    # ---------------------------------------------------------------- pages
    def new_page(self, first=False):
        self.page = self.doc.new_page(width=W, height=H)
        self.page_no += 1
        p = self.page
        # paper + hairline top rule
        p.draw_rect(fitz.Rect(0, 0, W, H), color=None,
                    fill=E.hex_rgb(E.PAPER))
        p.draw_rect(fitz.Rect(0, 0, W, 3.2), color=None,
                    fill=E.hex_rgb(E.GOLD))
        # running head (skip on the cover)
        if not first:
            hh = mk([[{"t": "از گات تا سازمان تجارت جهانی — نوشتار ارائه",
                       "size": 7.4, "color": E.GREY_T}]], 7.4, E.GREY_T,
                    "regular", 1.2, "right")
            p.insert_htmlbox(fitz.Rect(ML, 26, W - MR, 44), hh,
                             css=css(7.4, 1.2, "right"), archive=ARCH,
                             scale_low=1)
            p.draw_line(fitz.Point(ML, 42), fitz.Point(W - MR, 42),
                        color=E.hex_rgb(E.GREY), width=0.6)
            p.insert_text((W - MR, H - 30), f"{self.page_no}",
                          fontname="helv", fontsize=8,
                          color=E.hex_rgb(E.GREY_T))
        self.y = TOP if first else TOP + 6
        if not first and self._next_kicker:
            self.kicker(self._next_kicker)
            self._next_kicker = None

    def mark_next(self, txt):
        """Label the following page, so a continued section still says where
        the reader is."""
        self._next_kicker = txt

    def space(self, h):
        self.y += h

    def need(self, h):
        if self.y + h > H - BOT:
            self.new_page()

    # ---------------------------------------------------------------- blocks
    def text_at(self, x, y, w, html, c, grow=600.0, step=14.0, min_h=14.0,
                slack=9.0):
        """Place html at (x, y) with width w, growing the box until it fits.

        insert_htmlbox draws *nothing* and returns -1 when the rect is a few
        points short, so a silent failure here would blank the page.
        """
        h = min_h
        limit = max(grow, min_h + 4 * slack + 40)
        while h <= limit:
            for pad in (0, 4, 9, 16):
                res = self.page.insert_htmlbox(
                    fitz.Rect(x, y, x + w, y + h + pad + slack), html, css=c,
                    archive=ARCH, scale_low=1)
                if res[0] >= 0:
                    return res[0]
            h += step
        print("WARN text_at failed:", html[:70])
        return -1

    def measure(self, html, c, size):
        tmp = self.scratch.new_page(width=CW, height=4000)
        res = tmp.insert_htmlbox(fitz.Rect(0, 0, CW, 3990), html, css=c,
                                 archive=ARCH, scale_low=1)
        blocks = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
        h = max([b["bbox"][3] for b in blocks] + [0])
        self.scratch.delete_page(-1)
        return h, res

    def para(self, blocks, size=10.6, color=None, weight="regular", lh=2.0,
             align="justify", gap=0.0, keep=0.0):
        size = size * self.scale
        gap = gap * self.scale
        html = mk(blocks, size, color, weight, lh, align)
        c = css(size, lh, align)
        h, _ = self.measure(html, c, size)
        h = max(h, size * lh)
        self.need(h + gap + keep)
        self.text_at(ML, self.y, CW, html, c, grow=h + size * 2.0,
                     step=size * 0.4, min_h=h, slack=size * 0.55)
        self.y += h + gap

    # ---------------------------------------------------------------- headings
    def _fit(self, x, y, w, html, c, size, lh, align="right", grow=4.0):
        """Measure the wrapped height at width w, then place it."""
        self.need(size * lh * 1.4)
        tmp = self.scratch.new_page(width=max(w, 40), height=3000)
        tmp.insert_htmlbox(fitz.Rect(0, 0, w, 2990), html, css=c,
                           archive=ARCH, scale_low=1)
        blocks = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
        h = max([b["bbox"][3] for b in blocks] + [0])
        self.scratch.delete_page(-1)
        h = max(h, size * lh)
        self.text_at(x, y, w, html, c, grow=h + size * 2.0,
                     step=size * 0.4, min_h=h, slack=size * 0.6)
        return h

    def kicker(self, txt, color=None):
        size, lh = 7.2, 1.2
        html = mk([[{"t": txt, "color": color or E.TEAL}]], size,
                  color or E.TEAL, "bold", lh, "right")
        c = css(size, lh, "right")
        h = self._fit(ML, self.y, CW, html, c, size, lh)
        self.y += h + 6

    def h1(self, txt, size=19.5, color=None, gap=4):
        lh = 1.45
        html = mk([[{"t": txt, "color": color or E.INK}]], size,
                  color or E.INK, "extrabold", lh, "right")
        c = css(size, lh, "right")
        h = self._fit(ML, self.y, CW, html, c, size, lh)
        self.y += h + gap

    def h2(self, txt, size=11.2, color=None, gap=2):
        lh = 1.5
        html = mk([[{"t": txt, "color": color or E.NAVY}]], size,
                  color or E.NAVY, "bold", lh, "right")
        c = css(size, lh, "right")
        h = self._fit(ML, self.y, CW, html, c, size, lh)
        self.y += h + gap

    def lead(self, text, size=9.8, color=None, weight="medium", lh=1.75,
             after=15.0):
        """Slide subtitle followed by the gold rule, spaced by measurement."""
        size = size * self.scale
        html = mk([[{"t": text, "size": size, "color": color or E.GREY_T,
                     "weight": weight}]], size, color or E.GREY_T, weight, lh,
                  "right")
        c = css(size, lh, "right")
        h = self._fit(ML, self.y, CW, html, c, size, lh)
        self.y += h + after
        self.rule()

    def rule(self, w=52, color=None, sw=1.6):
        self.page.draw_line(fitz.Point(W - MR, self.y),
                            fitz.Point(W - MR - w, self.y),
                            color=E.hex_rgb(color or E.GOLD), width=sw)
        self.y += 12

    def band(self, lines, fill=None, size=10.2, lh=1.95, pad=11):
        """Coloured callout with right-aligned text."""
        size = size * self.scale
        pad = pad * max(self.scale, 0.9)
        lines = _scale_runs(lines, self.scale)
        html = mk(lines, size, E.PAPER, "regular", lh, "right")
        c = css(size, lh, "right")
        tmp = self.scratch.new_page(width=CW - 26, height=3000)
        tmp.insert_htmlbox(fitz.Rect(0, 0, CW - 26, 2990), html, css=c,
                           archive=ARCH, scale_low=1)
        bl = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
        h = max([b["bbox"][3] for b in bl] + [0])
        self.scratch.delete_page(-1)
        h = max(h, size * lh) + pad * 2 + size * 0.45
        self.need(h + 8)
        rect = fitz.Rect(ML, self.y, W - MR, self.y + h)
        self.page.draw_rect(rect, color=None,
                            fill=E.hex_rgb(fill or E.NAVY), radius=0.02)
        self.text_at(ML + 14, self.y + pad, CW - 26, html, c,
                     grow=h, step=4, min_h=h - pad * 2,
                     slack=size * 0.55)
        self.y += h + 8

    def kvbox(self, label, text, label_color=None, size=9.8, lh=1.85):
        """Small bordered box: coloured label + body text."""
        size = size * self.scale
        html = mk([[{"t": label + "  ", "weight": "bold",
                     "color": label_color or E.TEAL, "size": size},
                    {"t": text, "size": size, "color": E.INK}]],
                  size, E.INK, "regular", lh, "right")
        c = css(size, lh, "right")
        tmp = self.scratch.new_page(width=CW - 26, height=3000)
        tmp.insert_htmlbox(fitz.Rect(0, 0, CW - 26, 2990), html, css=c,
                           archive=ARCH, scale_low=1)
        bl = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
        h = max([b["bbox"][3] for b in bl] + [0])
        self.scratch.delete_page(-1)
        h = max(h, size * lh * 1.4) + 16
        self.need(h + 8)
        self.page.draw_rect(fitz.Rect(ML, self.y, W - MR, self.y + h),
                            color=E.hex_rgb(E.GREY), fill=E.hex_rgb(E.IVORY),
                            width=0.6, radius=0.02)
        self.page.draw_rect(fitz.Rect(W - MR - 3, self.y, W - MR, self.y + h),
                            color=None, fill=E.hex_rgb(E.TEAL))
        self.text_at(ML + 12, self.y + 8, CW - 26, html, c,
                     grow=h, step=4, min_h=h - 16, slack=size * 0.55)
        self.y += h + 8

    def bullet(self, text, size=10.4, lh=1.9, color=None, gap=2.5,
               rtl=True):
        size = size * self.scale
        gap = gap * self.scale
        al = "right" if rtl else "left"
        html = mk([[{"t": text}]], size, color or E.INK, "regular", lh, al)
        c = css(size, lh, al, rtl)
        indent = 14.0
        tmp = self.scratch.new_page(width=CW - indent, height=3000)
        tmp.insert_htmlbox(fitz.Rect(0, 0, CW - indent, 2990), html, css=c,
                           archive=ARCH, scale_low=1)
        blocks = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
        h = max([b["bbox"][3] for b in blocks] + [0])
        self.scratch.delete_page(-1)
        h = max(h, size * lh)
        self.need(h + gap)
        cy = self.y + size * 0.62
        cx = (W - MR - 4) if rtl else (ML + 4)
        self.page.draw_circle(fitz.Point(cx, cy), 1.9,
                              color=None, fill=E.hex_rgb(E.TEAL))
        self.text_at(ML, self.y, CW - indent, html, c, grow=h + size,
                     step=size * 0.35, min_h=h, slack=size * 0.55)
        self.y += h + gap

    def save(self, path):
        self.doc.save(path, garbage=4, deflate=True, clean=True)


# ==================================================================== build
SCALES = {}
MARK = {}
STRETCH = {}
INTRO_SCALE = 1.0




def render_intro(d, k=1.0):
    d.kicker("مقدمه")
    d.h1("چرا گذار از گات به WTO، یک مسئله‌ی حقوقی است؟", 19.0)
    d.rule()
    d.para([[{"t": T.ABSTRACT, "size": 10.8 * k, "color": E.INK}]],
           10.8 * k, E.INK, "regular", 2.0)
    d.space(8)
    d.band([[{"t": "تز در یک جمله:  ", "weight": "bold", "color": E.GOLD_L,
              "size": 10.4 * k},
             {"t": "WTO وارث کامل گات نیست؛ «تأسیس مجدد همراه با تداوم» است.",
              "size": 10.4 * k, "color": "#FFFFFF", "weight": "medium"}]],
           E.NAVY, 10.4 * k, 1.9, 12)
    d.space(10)
    for title, paras in T.INTRO:
        d.need(112 * k)                  # keep the heading with its text
        d.h2(title, 11.6 * k)
        for para in paras:
            d.para(para, 10.4 * k, "#3B4757", "regular", 1.95, gap=4 * k)
        d.space(6 * k)
        d.mark_next("مقدمه  ·  ادامه")


def fit_intro(target=3):
    """Compress the introduction just enough to end on page `target`."""
    for k in [1.0, 0.98, 0.96, 0.94, 0.92, 0.90, 0.88, 0.86, 0.84]:
        probe = Doc({})
        probe.new_page()
        before = probe.page_no
        render_intro(probe, k)
        if probe.page_no - before + 1 <= target:
            return k
    return 0.84


def render_slide(d, s, extra=0.0, idx=None):
    """One page per slide: what is on screen, the spoken text, the key line,
    the hand-off. Everything is scaled by d.scale so it lands on one page."""
    num = fa_num(idx) if idx else s["n"]
    d.kicker(f"اسلاید {num}  ·  {s['short']}  ·  زمان تقریبی: {s['time']}")
    d.h1(s["title"], 17.5)
    d.lead(s["sub"])
    d.kvbox("آنچه روی اسلاید است:", s["see"], E.GREY_T, 9.2, 1.75)
    d.space(2 + extra * 0.5)
    d.h2("متن گفتار", 11.0)
    for para in s["script"]:
        d.para(para, 10.5, E.INK, "regular", 2.0, gap=5 + extra)
    d.space(2 + extra * 0.5)
    d.kvbox("نکته‌ی کلیدی:", s["key"], E.RED, 10.0, 1.82)
    d.band([[{"t": "گذار:  ", "weight": "bold", "color": E.GOLD_L,
              "size": 9.8},
             {"t": s["transition"], "size": 9.8, "color": E.PAPER}]],
           E.NAVY, 9.8, 1.88)
    # keyword line: pinned to the foot of the page so it can never push the
    # page over and create a stray continuation page
    kw = mk([[{"t": "کلیدواژه‌ها:  ", "size": 8.2, "color": E.GOLD,
               "weight": "bold"},
              {"t": "  ·  ".join(s["keys"]), "size": 8.2, "color": E.GREY_T}]],
            8.2, E.GREY_T, "medium", 1.6, "right")
    kc = css(8.2, 1.6, "right")
    tmp = d.scratch.new_page(width=CW, height=200)
    tmp.insert_htmlbox(fitz.Rect(0, 0, CW, 190), kw, css=kc, archive=ARCH,
                       scale_low=1)
    bl = tmp.get_text("dict", flags=fitz.TEXTFLAGS_TEXT)["blocks"]
    kh = max([b["bbox"][3] for b in bl] + [13.0])
    d.scratch.delete_page(-1)
    ky = H - 48 - kh                     # fixed baseline, like a running foot
    d.text_at(ML, ky, CW, kw, kc, grow=kh + 4, min_h=kh, slack=6)


def plan_stretch():
    """Spread the leftover room on a slide page over its paragraph gaps so the
    page reads as a designed page instead of a half-empty one. Verified with a
    probe render, so the keyword line can never be pushed to a new page."""
    for s in T.SLIDES:
        probe = Doc(SCALES)
        probe.scale = SCALES.get(s["n"], 1.0)
        probe.new_page()
        render_slide(probe, s)
        left = (H - BOT) - probe.y
        n = len(s["script"]) + 2      # gaps actually applied by render_slide
        v = max(0.0, min(left / n * 0.90, 26.0))
        while v > 0:
            STRETCH[s["n"]] = v
            probe = Doc(SCALES)
            probe.scale = SCALES.get(s["n"], 1.0)
            base = probe.page_no
            probe.new_page()
            render_slide(probe, s, v)
            if probe.page_no <= base + 1 and probe.y <= H - BOT + 8:
                break
            v -= 0.5
        STRETCH[s["n"]] = round(max(v, 0.0), 2)
    return STRETCH


def _fits(k, s):
    SCALES[s["n"]] = k
    probe = Doc(SCALES)
    probe.scale = k
    base = probe.page_no          # cover page from __init__
    probe.new_page()              # same start offset as the real run
    render_slide(probe, s)
    return probe.page_no <= base + 1 and probe.y <= H - BOT + 6


def fit_all(hi=1.20):
    """Pick, per slide, the largest type size that still fits on one page."""
    out = {}
    for s in T.SLIDES:
        best = 0.84
        k = 0.88
        while k <= hi + 1e-9:
            if _fits(k, s):
                best = k
                k += 0.03
            else:
                break
        out[s["n"]] = round(best, 2)
    SCALES.clear()
    SCALES.update(out)
    return out


def build(verbose=True):
    d = Doc()

    # ------------------------------------------------------------- cover
    p = d.page
    p.draw_rect(fitz.Rect(0, 0, W, H), color=None, fill=E.hex_rgb(E.NAVY))
    p.draw_rect(fitz.Rect(0, 0, W, 7), color=None, fill=E.hex_rgb(E.GOLD))
    # subtle image band
    img = E.prep_image(os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "assets", "deck", "cover_port.jpg"), W, 300, "cover", (0.5, 0.6))
    p.insert_image(fitz.Rect(0, H - 300, W, H), filename=img,
                   keep_proportion=False, overlay=True)
    p.draw_rect(fitz.Rect(0, H - 300, W, H), color=None,
                fill=E.hex_rgb(E.NAVY), fill_opacity=0.90)

    d.text_at(W - MR - 230, 88, 230,
              mk([[{"t": "پرونده‌ی ویژه  |  سازمان‌های بین‌المللی", "size": 9.0,
                    "color": E.GOLD_L, "weight": "bold"}]], 9.0, E.GOLD_L,
                 "bold", 1.3, "right"),
              css(9.0, 1.3, "right"), grow=20, min_h=12)
    p.draw_line(fitz.Point(W - MR, 112), fitz.Point(W - MR - 150, 112),
                color=E.hex_rgb(E.GOLD), width=1.0)

    d.text_at(ML, 128, CW,
              mk([[{"t": "نوشتار ارائه", "size": 11, "color": E.GOLD_L,
                    "weight": "bold"}]], 11, E.GOLD_L, "bold", 1.4, "right"),
              css(11, 1.4, "right"), grow=22, min_h=16)

    d.text_at(ML, 168, CW,
              mk([[{"t": "از گات تا", "size": 38, "color": E.PAPER,
                    "weight": "black"}],
                  [{"t": "سازمان تجارت جهانی", "size": 38, "color": E.PAPER,
                    "weight": "black"}]], 38, E.PAPER, "black", 1.5, "right"),
              css(38, 1.5, "right"), grow=170, min_h=120)

    p.draw_line(fitz.Point(W - MR, 344), fitz.Point(W - MR - 190, 344),
                color=E.hex_rgb(E.GOLD), width=2.4)

    d.text_at(ML, 356, CW,
              mk([[{"t": "جانشینی حقوقی و تحول نهادی", "size": 15.0,
                    "color": E.GOLD_L, "weight": "medium"}],
                  [{"t": "در نظام تجارت چندجانبه", "size": 15.0,
                    "color": E.GOLD_L, "weight": "medium"}]], 15.0, E.GOLD_L,
                 "medium", 1.85, "right"),
              css(15.0, 1.85, "right"), grow=90, min_h=56)

    d.text_at(ML, 442, CW,
              mk([[{"t": "مقدمه، متن گفتار هر اسلاید، پرسش‌های محتمل و منابع",
                    "size": 9.6, "color": "#C6CFDA"}]], 9.6, "#C6CFDA",
                 "regular", 1.7, "right"),
              css(9.6, 1.7, "right"), grow=24, min_h=16)

    # presenter card (three explicit rows so nothing can spill)
    p.draw_rect(fitz.Rect(ML, 486, W - MR, 612), color=E.hex_rgb(E.GOLD),
                fill=E.hex_rgb("#0A1524"), width=0.8, radius=0.02)
    rows = [
        (498, "ارائه‌دهنده:", T.PRESENTER, 11.6, E.PAPER, "semibold"),
        (532, "استاد درس:", T.PROFESSOR, 11.6, E.PAPER, "semibold"),
        (570, "درس:", "سازمان‌های بین‌المللی  ·  " + T.FACULTY, 9.8,
         "#C6CFDA", "regular"),
    ]
    for ry, lab, val, sz, col, wt in rows:
        d.text_at(ML + 16, ry, CW - 32,
                  mk([[{"t": lab + "  ", "size": 9.2, "color": "#9FA9B6"},
                       {"t": val, "size": sz, "color": col, "weight": wt}]],
                     9.2, "#9FA9B6", "regular", 1.7, "right"),
                  css(9.2, 1.7, "right"), grow=40, min_h=20, step=5)

    d.text_at(ML, H - 46, CW,
              mk([[{"t": "۱۶ اسلاید  ·  نسخه‌ی هم‌خوان با فایل PPTX و PDF ارائه",
                    "size": 8.2, "color": "#8E97A3"}]], 8.2, "#8E97A3",
                 "regular", 1.6, "right"),
              css(8.2, 1.6, "right"), grow=22, min_h=14)

    # ------------------------------------------------------------- فهرست
    d.new_page()
    d.kicker("فهرست مطالب")
    d.h1("آنچه در این سند می‌خوانید")
    d.rule()
    d.space(2)
    for lab, txt, pno in T.TOC:
        d.need(34)
        html = mk([[{"t": lab + "  ", "size": 10.4, "weight": "bold",
                     "color": E.NAVY},
                    {"t": "—  " + txt, "size": 9.4, "color": E.GREY_T}]],
                  10, E.INK, "regular", 1.85, "right")
        d.page.insert_htmlbox(fitz.Rect(ML, d.y, W - MR - 34, d.y + 42), html,
                              css=css(10, 1.85, "right"), archive=ARCH,
                              scale_low=1)
        # dotted leader + page number
        pn = T.PAGES.get(pno) if pno else None
        pn = fa_num(pn) if pn else ""
        if pn:
            d.page.insert_htmlbox(
                fitz.Rect(W - MR - 30, d.y, W - MR, d.y + 26),
                mk([[{"t": pn, "size": 9.0, "color": E.GOLD}]], 9.0, E.GOLD,
                   "bold", 1.6, "right"),
                css=css(9.0, 1.6, "right"), archive=ARCH, scale_low=1)
        d.y += 31
    d.space(10)
    d.band([[{"t": "چگونه بخوانیم:  ", "weight": "bold", "color": E.GOLD,
              "size": 10.0},
             {"t": "برای هر اسلاید چهار جزء آمده است: «آنچه روی اسلاید است»، "
                   "«متن گفتار»، «نکته‌ی کلیدی» و «گذار». متن گفتار را می‌توان "
                   "کلمه‌به‌کلمه خواند یا با زبان خود بازگفت؛ برای هر اسلاید "
                   "یک صفحه در نظر گرفته شده تا هنگام اجرا چیزی را گم نکنید.",
              "size": 10.0}]], E.NAVY, 10.0, 1.95)
    d.space(8)
    d.kvbox("زمان کل:", "گفتار کامل ۱۸ تا ۲۰ دقیقه، و در اجرای فشرده ۱۶ دقیقه "
                        "·  با احتساب پرسش و پاسخ: بیست‌وپنج دقیقه",
            E.TEAL, 9.6, 1.85)

    # ------------------------------------------------------------- مقدمه
    d.mark_next(None)
    d.new_page()
    MARK["intro"] = d.page_no
    render_intro(d, INTRO_SCALE)

    # ------------------------------------------------------------- اسلایدها
    d.mark_next(None)
    for i, s in enumerate(T.SLIDES, start=1):
        d.scale = SCALES.get(s["n"], 1.0)
        d.new_page()
        MARK["s%02d" % i] = d.page_no
        render_slide(d, s, STRETCH.get(s["n"], 0.0), idx=i)

    # ------------------------------------------------------------- پرسش‌ها
    d.mark_next(None)
    d.new_page()
    MARK["qa"] = d.page_no
    d.kicker("پیوست یک")
    d.h1("ده پرسش محتمل، با پاسخ کوتاه")
    d.rule()
    d.para([[{"t": "این پاسخ‌ها برای لحظه‌ی پرسش و پاسخ نوشته شده‌اند: کوتاه، "
                   "مستند، و بدون حاشیه‌روی. اگر پرسشی خارج از این فهرست بود، "
                   "بهترین پاسخ این است که به متن سند ارجاع دهید.", "size": 10.0,
             "color": "#3B4757"}]], 10.0, E.INK, "regular", 1.95)
    d.space(4)
    for i, (q, a) in enumerate(T.QA, start=1):
        if i == 6:                     # balance the appendix over two pages
            d.new_page()
            d.kicker("پیوست یک  ·  ادامه")
            d.h2("پرسش‌های ۶ تا ۱۰", 11.5)
            d.space(2)
        d.need(74)
        d.para([[{"t": f"{i}. ", "size": 10.4, "weight": "black",
                  "color": E.GOLD},
                 {"t": q, "size": 10.4, "weight": "bold", "color": E.NAVY}]],
               10.4, E.NAVY, "bold", 1.6, align="right", gap=5)
        d.para(a, 9.9, "#4B5563", "regular", 1.9, gap=10)

    # closing page: a spoken ending plus how to behave in the Q&A
    d.new_page()
    d.kicker("پیوست یک  ·  بستن جلسه")
    d.h1("چهار جمله برای پایان، و سه قاعده برای پرسش", 16.5)
    d.rule()
    d.h2("جمع‌بندی شفاهی (حدود ۴۵ ثانیه)", 11.4)
    for para in T.CLOSING:
        d.para(para, 10.4, E.INK, "regular", 2.0, gap=5)
    d.space(6)
    d.rule(46, E.GOLD, 1.2)
    d.h2("سه قاعده در جلسه‌ی پرسش و پاسخ", 11.4)
    for t in ["اگر پاسخ را نمی‌دانید، بگویید «داده‌ی دقیقش را ندارم، اما منطق "
              "استدلال این است…»؛ حدس زدن، اعتبار کل ارائه را خدشه‌دار می‌کند.",
              "هر پاسخ را به یکی از سه واژه‌ی تداوم، تحول یا چالش برگردانید؛ "
              "این کار بحث را در چارچوب نگه می‌دارد.",
              "برای پرسش‌های سیاسی، به متن سند ارجاع دهید: «خواست سیاسی، "
              "قاعده را تغییر نمی‌دهد؛ اجرای قاعده را.»"]:
        d.bullet(t, 9.8, 1.9, "#4B5563", gap=6)

    # ------------------------------------------------------------- منابع
    d.new_page()
    MARK["sources"] = d.page_no
    d.kicker("پیوست دو")
    d.h1("منابع و ارجاعات")
    d.rule()
    for src in T.SOURCES:
        d.bullet(src, 9.6, 1.9, "#3B4757", gap=5)
    d.space(8)
    d.kvbox("ارجاع به فایل ارائه:",
            "این سند بر پایه‌ی فایل «از گات تا سازمان تجارت جهانی — نسخه‌ی "
            "ویرایشی» (۱۶ اسلاید، ۱۶:۹) نوشته شده و شماره‌ی هر بخش با شماره‌ی "
            "اسلاید در آن فایل یکی است.", E.TEAL, 9.4, 1.85)
    d.space(4)
    d.band([[{"t": "یادداشت:  ", "weight": "bold", "color": E.GOLD_L,
              "size": 9.6},
             {"t": "همه‌ی اعداد این سند با تاریخ و منبع آمده‌اند. دو عدد "
                   "«پیش‌بینی» (۲۰۲۶ و ۲۰۲۷) از داده‌ی قطعی جدا ذکر شده‌اند؛ "
                   "در پاسخ به پرسش‌ها این تفکیک را حفظ کنید.", "size": 9.6}]],
           E.NAVY, 9.6, 1.9)

    T.PAGES.clear()
    T.PAGES.update(MARK)
    out = os.path.join(OUT_DIR, "از گات تا سازمان تجارت جهانی — نوشتار ارائه.pdf")
    d.save(out)
    print("pdf ->", out, os.path.getsize(out), "pages:", d.page_no)
    return out


def main():
    global INTRO_SCALE
    fit_all()
    INTRO_SCALE = fit_intro()
    print("scales:", {k: v for k, v in sorted(SCALES.items()) if v < 1.0},
          "intro", INTRO_SCALE)
    plan_stretch()
    build()          # first pass: discover page numbers
    build()          # second pass: table of contents with real page numbers


if __name__ == "__main__":
    main()
