# -*- coding: utf-8 -*-
"""Build slide 11 (DSU flow, RTL) as a standalone one-slide PPTX.

    python deck/slide11.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import engine as E
import slides as S

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "deliverables",
                   "اسلاید ۱۱ — زنجیره حل اختلاف (راست‌به‌چپ).pptx")

if __name__ == "__main__":
    E.render_pptx([S.SLIDES[10]], OUT, standalone=True)
    print("pptx ->", OUT, os.path.getsize(OUT))
