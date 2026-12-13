import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

import engine
from engine import Pdf, render_pptx
import slides as S

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "deliverables")
os.makedirs(OUT, exist_ok=True)

t0 = time.time()
pdf = Pdf()
for i, sl in enumerate(S.SLIDES, start=1):
    pdf.render(sl, i)
    print(f"rendered {sl.sid} ({len(sl.els)} elements)")

pdf_path = os.path.join(OUT, "From GATT to WTO - Editorial Deck.pdf")
pdf.save(pdf_path)
print("pdf ->", pdf_path, os.path.getsize(pdf_path))

if pdf.warnings:
    print("\n--- layout warnings ---")
    for w in pdf.warnings[:80]:
        print(w)
    print(f"({len(pdf.warnings)} total)")

if "--pptx" in sys.argv:
    pptx_path = os.path.join(OUT, "From GATT to WTO - Editorial Deck.pptx")
    render_pptx(S.SLIDES, pptx_path)
    print("pptx ->", pptx_path, os.path.getsize(pptx_path))

print(f"done in {time.time()-t0:.1f}s")
