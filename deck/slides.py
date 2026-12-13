# -*- coding: utf-8 -*-
"""All 16 slides of the redesigned editorial deck."""
from __future__ import annotations

from engine import (W, H, Slide, NAVY, NAVY2, INK, IVORY, PAPER, TEAL, TEAL_L,
                    GOLD, GOLD_L, RED, GREY, GREY_T, rect, text, img, line,
                    poly, circle)
from devices import (topbar, title, kicker, rule_under, source, chip, statnum,
                     hair, bullet_dot, arrow_h, region_map, map_png)

D = "assets/deck"
COVER = f"{D}/cover_port.jpg"
PORT = f"{D}/cover_port.jpg"
WTOB = f"{D}/wto_building.jpg"
NEGOT = f"{D}/negotiation.jpg"
ARCH = f"{D}/archive_1947.jpg"
CHAIR = f"{D}/empty_chair.jpg"
CITY = f"{D}/tehran_city.jpg"

KW = "· "

# ===========================================================================
# 01 — cover
# ===========================================================================
s = Slide("s01", NAVY)
s.meta["title"] = "جلد — از گات تا سازمان تجارت جهانی"
s.add(img(COVER, 0, 0, W, H, mode="cover", focus=(0.55, 0.5)))
s.add(rect(0, 0, 624, H, fill=NAVY, op=0.93))
s.add(rect(624, 0, 120, H, fill=NAVY, op=0.55))
s.add(rect(0, 0, W, H, fill=NAVY, op=0.10))
s.add(rect(0, 0, W, 6, fill=GOLD))
s.add(text(596, 46, 330, 16, s="پرونده‌ی ویژه  |  سازمان‌های بین‌المللی", size=10.5,
           color=GOLD_L, weight="bold", align="right", lh=1.2))
s.add(line(596, 72, 274, 72, color=GOLD, sw=1.2))
s.add(text(96, 96, 500, 120, s="از گات تا سازمان\nتجارت جهانی", size=50,
           color=PAPER, weight="black", align="right", lh=1.26))
s.add(line(596, 262, 300, 262, color=GOLD, sw=3))
s.add(text(196, 278, 400, 56,
           s="جانشینی حقوقی و تحول نهادی\nدر نظام تجارت چندجانبه", size=19,
           color=GOLD_L, weight="medium", align="right", lh=1.55))
s.add(text(276, 352, 320, 14, s="FROM GATT TO WTO  —  LEGAL AND INSTITUTIONAL SUCCESSION",
           size=7.2, color="#AEB7C3", weight="bold", align="right", lh=1.2))
s.add(text(360, 378, 236, 14, s="دانشکده حقوق  ·  بهار ۱۴۰۵", size=8.4,
           color="#8E97A3", align="right", lh=1.0))
s.add(rect(276, 406, 320, 80, fill="#0A1524", op=0.55, radius_px=6,
           stroke=GOLD, sw=0.8))
s.add(text(292, 418, 292, 58,
           runs=[[{"t": "ارائه‌دهنده:  ", "size": 9.4, "color": "#9FA9B6"},
                  {"t": "احمدرضا صادقی", "size": 11.0, "color": PAPER,
                   "weight": "semibold"}],
                 [{"t": "استاد درس:  ", "size": 9.4, "color": "#9FA9B6"},
                  {"t": "دکتر عقیل محمدی", "size": 11.0, "color": PAPER,
                   "weight": "semibold"}]], size=10.2, color=PAPER,
           weight="regular", align="right", lh=1.9))
s.notes = ("اسلاید جلد. عنوان و زیرعنوان را با مکث بخوانید؛ بگویید این ارائه یک تحلیل "
           "حقوقی-نهادی از گذار گات به WTO است، نه یک تاریخ روایی صرف.")
SLIDES = [s]

# ===========================================================================
# 02 — roadmap
# ===========================================================================
s = Slide("s02", IVORY)
s.meta["title"] = "نقشه‌ی روایی"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(topbar("ROADMAP"))
s.add(kicker("نقشه‌ی روایی ارائه", 926, 66, w=300))
s.add(text(96, 78, 560, 86, s="از یک موافقت‌نامه‌ی تجاری\nتا معماری نهادی جهانی",
           size=27, color=INK, weight="extrabold", align="right", lh=1.34))
s.add(line(656, 190, 596, 190, color=GOLD, sw=2.4))
s.add(text(96, 198, 430, 24, s="هفت گام تحلیلی، از موافقت‌نامه تا بحران.",
           size=10.4, color=GREY_T, align="right", lh=1.4))

STEPS = [("۰۱", "پیدایش GATT", "۱۹۴۷", "موافقت‌نامه‌ی موقت"),
         ("۰۲", "محدودیت‌های ساختاری", "۱۹۴۷–۱۹۸۶", "خلأ نهادی و موضوعی"),
         ("۰۳", "دور اروگوئه", "۱۹۸۶–۱۹۹۴", "تعهد واحد"),
         ("۰۴", "تأسیس WTO", "۱۹۹۵", "شخصیت حقوقی جدید"),
         ("۰۵", "تحول حقوقی", "۱۹۹۵–۲۰۰۱", "تداوم قواعد گات"),
         ("۰۶", "بحران نهادی", "۲۰۱۷–۲۰۲۶", "استیناف و بن‌بست"),
         ("۰۷", "آینده‌ی نظام", "۲۰۲۶ ←", "اصلاح یا فرسایش")]
x0, step = 856, 122
for i, (num, name, yr, sub) in enumerate(STEPS):
    cx = x0 - i * step
    accent = i in (3, 5)
    s.add(circle(cx, 268, 22, fill=NAVY if not accent else (TEAL if i == 3 else RED)))
    s.add(text(cx - 30, 258, 60, 20, s=num, size=12.5, color=PAPER, weight="bold",
               align="center", lh=1.2))
    s.add(text(cx - 56, 302, 112, 22, s=yr, size=9.4, color=GOLD, weight="bold",
               align="center", lh=1.0))
    s.add(text(cx - 60, 324, 120, 46, s=name, size=12.2, color=INK,
               weight="extrabold", align="center", lh=1.35))
    s.add(text(cx - 60, 368, 120, 34, s=sub, size=8.6, color=GREY_T,
               align="center", lh=1.35))
    if i < len(STEPS) - 1:
        s.add(line(cx - 126, 268, cx - 24, 268, color="#C9C2B6", sw=1.4))
s.add(line(880, 428, 96, 428, color=GREY, sw=0.7))
s.add(rect(96, 438, 760, 60, fill=PAPER, radius_px=4, stroke=GREY, sw=0.7))
s.add(rect(96, 438, 4, 60, fill=TEAL))
s.add(text(118, 438, 720, 60,
           runs=[[{"t": "استدلال راهنما:  ", "weight": "bold", "color": TEAL, "size": 11.4},
                  {"t": "WTO نه جانشین گات، بلکه «تأسیس مجدد همراه با تداوم» است؛ "
                        "قواعد کهن ماندند، اما شخصیت حقوقی، دامنه و ضمانت اجرا دگرگون شد.",
                   "size": 11.4, "color": INK}]],
           size=11.4, align="right", lh=1.62, anchor="middle"))
s.add(source("منبع: تدوین نویسنده بر پایه‌ی متن موافقت‌نامه‌ی مراکش و سند تأسیس WTO (۱۹۹۴)."))
s.notes = ("مسیر ارائه را در ۳۰ ثانیه مرور کنید: هفت گام، از پیدایش گات تا آینده‌ی نظام. "
           "تأکید کنید که گام ۴ و ۵ قلب استدلال‌اند.")
SLIDES.append(s)

# ===========================================================================
# 03 — history
# ===========================================================================
s = Slide("s03", IVORY)
s.meta["title"] = "زمینه‌ی تاریخی — از برتون وودز تا شکست ITO"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(img(ARCH, 0, 0, 372, H, mode="cover", focus=(0.45, 0.5)))
s.add(rect(0, 0, 372, H, fill=NAVY, op=0.12))
s.add(rect(0, 0, W, 7, fill=NAVY))
s.add(text(398, 28, 528, 16, s="HISTORICAL BACKGROUND", size=9.5, color=GOLD,
           weight="bold", align="left", lh=1.0))
s.add(text(398, 54, 528, 46, s="از برتون وودز تا شکست ITO", size=27, color=INK,
           weight="extrabold", align="right", lh=1.2))
s.add(line(926, 106, 860, 106, color=GOLD, sw=2.2))
s.add(text(398, 116, 528, 34,
           s="نظم تجارت پس از جنگ، در سایه‌ی سه نهاد برتون وودز متولد شد؛ اما سومین نهاد هرگز پا نگرفت.",
           size=11, color=GREY_T, align="right", lh=1.55))

TL = [("۱۹۴۴", "برتون وودز", "پول و بازسازی؛ تجارت بیرون از توافق ماند", NAVY),
      ("۱۹۴۶–۴۸", "مذاکرات ITO", "منشور هاوانا: بلندپروازی نهادی برای تجارت", TEAL),
      ("مارس ۱۹۴۸", "منشور هاوانا", "امضا شد، اما هرگز به تصویب نرسید", GOLD),
      ("دسامبر ۱۹۵۰", "شکست ITO", "کنگره‌ی آمریکا: پایان یک ایده‌ی نهادی", RED)]
y0, step = 168, 76
s.add(line(884, y0 + 14, 884, y0 + 3 * step + 14, color="#D5CFC5", sw=1.1))
for i, (yr, name, sub, col) in enumerate(TL):
    y = y0 + i * step
    s.add(circle(884, y + 14, 5.5, fill=col))
    s.add(text(770, y, 96, 16, s=yr, size=9, color=col, weight="bold",
               align="right", lh=1.0))
    s.add(text(560, y - 1, 200, 20, s=name, size=12.6, color=INK,
               weight="extrabold", align="right", lh=1.1))
    s.add(text(398, y + 21, 480, 34, s=sub, size=9.4, color=GREY_T,
               align="right", lh=1.4))

s.add(line(398, 462, 926, 462, color=GREY, sw=0.7))
s.add(text(398, 470, 528, 38,
           runs=[[{"t": "نتیجه:  ", "weight": "bold", "color": RED, "size": 10.4},
                  {"t": "آن‌چه اجرا شد، نه سازمانِ مقرر در هاوانا، بلکه بخش تعرفه‌ای آن بود: "
                        "گات ۱۹۴۷ — موافقت‌نامه‌ای موقت که ۴۷ سال دوام آورد.",
                   "size": 10.4, "color": INK}]],
           size=10.4, align="right", lh=1.55))
s.add(rect(0, H - 34, 372, 34, fill="#0A1524", op=0.62))
s.add(text(12, H - 24, 348, 20,
           s="تصویر: بازسازی مفهومی — تصویر تولیدی، نه سند تاریخی",
           size=6.6, color="#C9CFD8", align="left", lh=1.0))
s.notes = ("تأکید: گات یک «توقف‌گاه» بود، نه انتخاب مطلوب. توضیح دهید چرا ITO شکست خورد "
           "(عدم تصویب در کنگره) و چرا گات موقت ماند.")
SLIDES.append(s)

# ===========================================================================
# 04 — GATT 1947
# ===========================================================================
s = Slide("s04", NADED := NAVY)
s.meta["title"] = "گات ۱۹۴۷"
s.add(rect(0, 0, W, H, fill=NAVY))
s.add(rect(0, 0, W, 7, fill=GOLD))
s.add(text(34, 26, 500, 16, s="GATT 1947", size=9.5, color=GOLD_L, weight="bold",
           align="left", lh=1.0))
s.add(text(96, 52, 500, 76, s="نظم تجارت جهانی\nاز یک موافقت‌نامه آغاز شد", size=27,
           color=PAPER, weight="extrabold", align="right", lh=1.3))
s.add(line(596, 130, 540, 130, color=GOLD, sw=2.2))
s.add(line(96, 148, 420, 148, color="#3A4A61", sw=0.7))
s.add(text(96, 156, 420, 40, s="گات در ۱۹۴۷ نه یک سازمان، بلکه یک معاهده‌ی چندجانبه بود که "
           "به‌جای نهاد، بر تعرفه و بی‌تبعیضی تکیه می‌کرد.", size=10.2,
           color="#C6CFDA", align="right", lh=1.6))

s.add(text(560, 142, 370, 16, s="اصول بنیادین", size=9.4, color=GOLD, weight="bold",
           align="right", lh=1.0))
PR = [("دولت کامله‌الوداد", "Most-Favoured-Nation", "ماده I — هر امتیازی که به یک عضو داده شود، به همه می‌رسد"),
      ("رفتار ملی", "National Treatment", "ماده III — کالای وارداتی از کالای داخلی بدتر رفتار نمی‌بیند"),
      ("کاهش تعرفه", "Tariff Reduction", "تعهدات تثبیت‌شده در جدول امتیازات"),
      ("شفافیت", "Transparency", "انتشار قوانین تجاری و رویه‌های گمرکی"),
      ("پیش‌بینی‌پذیری", "Predictability", "بند پدریزرگ؛ ممنوعیت محدودیت‌های کمّی")]
y = 164
for name, en, desc in PR:
    s.add(rect(548, y, 382, 54, fill=NAVY2, radius_px=3))
    s.add(rect(924, y, 6, 54, fill=GOLD))
    s.add(text(566, y + 6, 340, 18,
               runs=[[{"t": name + "  ", "size": 12.4, "color": PAPER, "weight": "bold"},
                      {"t": en, "size": 8.4, "color": GOLD_L, "weight": "medium"}]],
               size=12, align="right", lh=1.3))
    s.add(text(566, y + 28, 340, 22, s=desc, size=8.8, color="#B9C2CE",
               align="right", lh=1.35))
    y += 62

s.add(line(96, 300, 420, 300, color="#3A4A61", sw=0.7))
NUMS = [("۲۳", "کشور مؤسس", "ژنو، ۱۹۴۷", 38),
        ("۴۵ هزار", "امتیاز تعرفه‌ای", "در نخستین دور", 27),
        ("۴۷", "سال عمر موقت", "۱۹۴۷ تا ۱۹۹۴", 38)]
yy = 306
for num, lab, note, sz in NUMS:
    s.add(text(96, yy + (38 - sz) * 0.5, 196, 46, s=num, size=sz, color=GOLD,
               weight="black", align="right", lh=1.0))
    s.add(text(306, yy - 2, 116, 22, s=lab, size=10.4, color=PAPER, weight="bold",
               align="right", lh=1.2))
    s.add(text(306, yy + 20, 116, 18, s=note, size=8, color="#8E97A3",
               align="right", lh=1.2))
    yy += 62
s.add(line(96, 500, 926, 500, color="#3A4A61", sw=0.6))
s.add(text(96, 508, 830, 20,
           s="گات ابزار دیپلماتیک بود، نه یک سازمان: دبیرخانه‌ای کوچک و بودجه‌ای محدود، "
             "بدون شخصیت حقوقی و بدون ارکان دائمی.",
           size=8.4, color="#9FA9B6", align="right", lh=1.3))
s.notes = ("پنج اصل را سریع مرور کنید و بگویید کدام‌یک در WTO تقویت شد. عدد ۲۳ کشور مؤسس "
           "و ۴۵ هزار امتیاز تعرفه‌ای را برای مقایسه با دور اروگوئه نگه دارید.")
SLIDES.append(s)

# ===========================================================================
# 05 — structural limits
# ===========================================================================
s = Slide("s05", IVORY)
s.meta["title"] = "چهار شکاف ساختاری"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(topbar("STRUCTURAL LIMITS"))
s.add(kicker("چهار شکاف", 926, 66))
s.add(text(96, 52, 470, 74, s="چرا چارچوب گات\nدیگر کافی نبود؟", size=26, color=INK,
           weight="extrabold", align="right", lh=1.34))
s.add(line(596, 158, 536, 158, color=GOLD, sw=2.4))

LIM = [("۰۱", "شکاف نهادی", "INSTITUTIONAL",
        "موافقت‌نامه‌ای موقت بدون شخصیت حقوقی بین‌المللی؛ "
        "اجلاس وزیران و سازوکار الزام‌آور نداشت.", "پاسخ: تأسیس WTO با شخصیت حقوقی مستقل"),
       ("۰۲", "شکاف حقوقی", "LEGAL",
        "اصل «اجماع» و ضعف ضمانت اجرا؛ توصیه‌های هیئت رسیدگی خودبه‌خود الزام‌آور نبود.",
        "پاسخ: DSU و معکوس‌شدن قاعده‌ی اجماع"),
       ("۰۳", "شکاف موضوعی", "SUBJECT-MATTER",
        "کشاورزی و منسوجات بیرون از قاعده؛ خدمات و مالکیت فکری اصلاً پوشش نداشت.",
        "پاسخ: GATS، TRIPS و موافقت‌نامه‌ی کشاورزی"),
       ("۰۴", "شکاف توسعه", "DEVELOPMENT",
        "رفتار ویژه و متفاوت پراکنده و ناکارآمد؛ اختلاف شمال–جنوب تشدید شد.",
        "پاسخ: تعهد واحد با انعطاف‌های محدود")]
pos = [(510, 172), (36, 172), (510, 316), (36, 316)]
for (num, name, en, body, resp), (x, y) in zip(LIM, pos):
    s.add(rect(x, y, 414, 128, fill=PAPER, radius_px=4, stroke=GREY, sw=0.7))
    s.add(rect(x + 408, y, 6, 128, fill=TEAL))
    s.add(circle(x + 30, y + 24, 15, fill=TEAL))
    s.add(text(x + 12, y + 17, 36, 16, s=num, size=10, color=PAPER, weight="bold",
               align="center", lh=1.0))
    s.add(text(x + 56, y + 12, 340, 24,
               runs=[[{"t": name, "size": 13.5, "color": INK, "weight": "extrabold"},
                      {"t": "   " + en, "size": 7.8, "color": TEAL, "weight": "bold"}]],
               size=13.5, align="right", lh=1.3))
    s.add(text(x + 24, y + 44, 372, 46, s=body, size=9.2, color="#48525F",
               align="right", lh=1.55))
    s.add(line(x + 24, y + 92, x + 382, y + 92, color=GREY, sw=0.6))
    s.add(text(x + 24, y + 97, 372, 25, s=resp, size=8.6, color=TEAL,
               weight="semibold", align="right", lh=1.2))

s.add(rect(36, 456, 888, 44, fill=NAVY, radius_px=3))
s.add(text(56, 462, 848, 32,
           runs=[[{"t": "نتیجه:  ", "size": 9.6, "color": GOLD, "weight": "black"},
                  {"t": "هر چهار شکاف یک ریشه داشتند — گات یک موافقت‌نامه بود، نه یک "
                        "سازمان؛ دور اروگوئه دقیقاً همین را اصلاح کرد.",
                   "size": 9.6, "color": PAPER}]], size=9.6, align="right",
           lh=1.4))
s.add(source("منبع: GATT 1947; فهم WTO از نظام چندجانبه؛ اسناد دور اروگوئه."))
s.notes = ("چهار شکاف را به‌صورت علت-پاسخ بخوانید: هر شکاف، یک پاسخ نهادی در WTO دارد. "
           "این اسلاید پل میان بخش تاریخی و بخش حقوقی است.")
SLIDES.append(s)

# ===========================================================================
# 06 — eight rounds
# ===========================================================================
s = Slide("s06", PAPER)
s.meta["title"] = "هشت دور مذاکره"
s.add(rect(0, 0, W, H, fill=PAPER))
s.add(topbar("EIGHT ROUNDS"))
s.add(kicker("۱۹۴۷ تا ۱۹۹۴", 926, 62))
s.add(text(96, 84, 700, 42, s="هشت دور مذاکره؛ مسیر شکل‌گیری یک نظم جدید",
           size=23, color=INK, weight="extrabold", align="right", lh=1.2))
s.add(line(926, 104, 866, 104, color=GOLD, sw=2.2))
s.add(text(150, 124, 720, 22,
           s="از ژنو تا مراکش: هر دور، دامنه‌ای تازه افزود؛ اما تنها دور آخر ساختار را تغییر داد.",
           size=10.2, color=GREY_T, align="right", lh=1.5))

ROUNDS = [("۱۹۴۷", "ژنو", "Geneva", 0.42, False),
          ("۱۹۴۹", "آنسی", "Annecy", 0.55, False),
          ("۱۹۵۱", "تورکی", "Torquay", 0.68, False),
          ("۱۹۵۶", "ژنو II", "Geneva II", 0.80, False),
          ("۱۹۶۰–۶۱", "دیلون", "Dillon", 0.92, False),
          ("۱۹۶۴–۶۷", "کندی", "Kennedy", 1.04, False),
          ("۱۹۷۳–۷۹", "توکیو", "Tokyo", 1.16, False),
          ("۱۹۸۶–۹۴", "اروگوئه", "Uruguay", 1.55, True)]
base, scale = 392, 116
for i, (yr, fa, en, wgt, big) in enumerate(ROUNDS):
    h = wgt * scale
    x = 872 - i * 88
    col = GOLD if not big else TEAL
    s.add(rect(x - 26, base - h, 52, h, fill=col if big else NAVY2,
               radius_px=2, op=1 if big else 0.86))
    s.add(text(x - 44, base - h - 20, 88, 18, s=en.upper(), size=7.4,
               color=TEAL if big else GREY_T, weight="bold", align="center",
               lh=1.0))
    s.add(text(x - 44, base + 8, 88, 20, s=fa, size=10.6 if big else 9.6,
               color=INK, weight="extrabold" if big else "bold", align="center",
               lh=1.2))
    s.add(text(x - 44, base + 26, 88, 16, s=yr, size=7.8,
               color=TEAL if big else "#8E97A3", weight="bold", align="center",
               lh=1.0))
s.add(line(30, base, 900, base, color="#C9C2B6", sw=1.0))
s.add(rect(96, 442, 830, 66, fill=IVORY, radius_px=4, stroke=GREY, sw=0.7))
s.add(rect(96, 442, 5, 66, fill=TEAL))
s.add(text(116, 452, 796, 48,
           runs=[[{"t": "دور اروگوئه:  ", "weight": "bold", "color": TEAL, "size": 11},
                  {"t": "۱۲۳ کشور، هشت سال مذاکره و نخستین بار ورود کشاورزی، خدمات و "
                        "مالکیت فکری به دستور کار — و تصمیم به تأسیس یک سازمان.",
                   "size": 11, "color": INK}]], size=11, align="right", lh=1.6))
s.add(source("منبع: WTO, The GATT years: from Havana to Marrakesh."))
s.notes = ("هشت دور را سریع رد کنید؛ روی نسبت خروجی هر دور تأکید کنید: تا دور کندی، "
           "مذاکره بر تعرفه متمرکز بود؛ از توکیو به بعد، موضوعات غیرتعرفه‌ای وارد شدند.")
SLIDES.append(s)

# ===========================================================================
# 07 — Uruguay & single undertaking
# ===========================================================================
s = Slide("s07", NAVY)
s.meta["title"] = "دور اوروگوئه و تعهد واحد"
s.add(rect(0, 0, W, H, fill=NAVY))
s.add(rect(0, 0, 7, H, fill=GOLD))
s.add(text(30, 30, 500, 16, s="URUGUAY ROUND  1986–1994", size=9.5, color=GOLD_L,
           weight="bold", align="left", lh=1.0))
s.add(text(60, 44, 540, 84, s="نقطه‌ای که قواعد بازی\nرا از نو نوشت", size=26, color=PAPER,
           weight="extrabold", align="right", lh=1.42))
s.add(line(596, 148, 540, 148, color=GOLD, sw=2.2))
s.add(text(60, 158, 520, 32,
           s="«تعهد واحد»: هیچ‌کس نمی‌تواند بخشی را بپذیرد و بخشی را رد کند.",
           size=10, color="#B9C2CE", align="right", lh=1.4))
s.add(line(30, 196, 606, 196, color="#3A4A61", sw=0.7))

# central diagram: single undertaking hub
hubx, huby = 306, 336
s.add(circle(hubx, huby, 84, fill=TEAL_L, op=0.14))
s.add(circle(hubx, huby, 58, fill=TEAL))
s.add(text(hubx - 54, huby - 30, 108, 24, s="تعهد واحد", size=12.4, color=PAPER,
           weight="black", align="center", lh=1.2))
s.add(text(hubx - 52, huby + 2, 104, 16, s="SINGLE UNDERTAKING", size=6.0,
           color="#CFE9EF", weight="bold", align="center", lh=1.0))
PILLARS = [("GATT 1994", "کالا", hubx - 20, huby + 148),
           ("GATS", "خدمات", hubx + 162, huby + 104),
           ("TRIPS", "مالکیت فکری", hubx + 238, huby - 52),
           ("DSU", "حل اختلاف", hubx + 66, huby - 130),
           ("AoA", "کشاورزی", hubx - 168, huby - 62),
           ("TPRM", "بازبینی سیاست", hubx - 190, huby + 78)]
for name, fa, px, py in PILLARS:
    s.add(line(hubx, huby, px, py, color="#3E7E8E", sw=1.0, op=0.9))
for name, fa, px, py in PILLARS:
    s.add(rect(px - 56, py - 21, 112, 44, fill=NAVY2, radius_px=22,
               stroke=GOLD, sw=0.9))
    s.add(text(px - 52, py - 16, 104, 18, s=name, size=9.4, color=PAPER,
               weight="bold", align="center", lh=1.0))
    s.add(text(px - 52, py + 2, 104, 16, s=fa, size=7.6, color=GOLD_L,
               align="center", lh=1.0))

s.add(rect(636, 222, 292, 286, fill="#0A1524", radius_px=5, op=0.85,
           stroke="#2E4058", sw=0.8))
s.add(text(654, 236, 256, 18, s="چرا این تغییر، ساختاری بود؟", size=10.4,
           color=GOLD, weight="bold", align="right", lh=1.0))
BUL = ["دامنه: از تعرفه به خدمات، سرمایه‌گذاری و مالکیت فکری",
       "عمق: از تعهد منفی به تعهد مثبت و هماهنگ‌سازی داخلی",
       "الزام‌آوری: اختلاف‌ها به یک نظام قضایی‌مانند سپرده شد",
       "عضویت: ورود یک‌باره به همه‌ی موافقت‌نامه‌ها"]
yy = 268
for b in BUL:
    s.add(bullet_dot(912, yy + 7, 2.6, GOLD))
    s.add(text(654, yy, 246, 40, s=b, size=9.2, color="#C6CFDA", align="right",
               lh=1.5))
    yy += 50
s.add(line(654, 474, 910, 474, color="#2E4058", sw=0.8))
s.add(text(654, 482, 256, 22,
           s="۱۹۹۴، مراکش: ۱۲۳ کشور، یک بسته، یک سازمان.",
           size=8.8, color=GOLD_L, weight="semibold", align="right", lh=1.3))
s.add(source("منبع: موافقت‌نامه‌ی مراکش (۱۹۹۴)؛ WTO, Understanding the WTO, ch. 1.", True))
s.notes = ("این اسلاید را کندتر ارائه کنید: تعهد واحد همان مکانیزمی است که WTO را از گات "
           "جدا می‌کند. اگر یک کشور عضو می‌شود، همه‌ی بسته را می‌پذیرد — به همین دلیل "
           "موضوعات جدید قدرت چانه‌زنی را تغییر دادند.")
SLIDES.append(s)

# ===========================================================================
# 08 — legal succession (thesis)
# ===========================================================================
s = Slide("s08", IVORY)
s.meta["title"] = "تز اصلی — تأسیس مجدد همراه با تداوم"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(topbar("LEGAL SUCCESSION  —  CORE ARGUMENT"))
s.add(kicker("تز اصلی", 926, 66))
s.add(text(96, 56, 520, 84, s="تأسیس مجدد،\nهمراه با تداوم", size=26, color=INK,
           weight="black", align="right", lh=1.40))
s.add(line(596, 148, 536, 148, color=GOLD, sw=2.4))

s.add(rect(96, 176, 830, 66, fill=NAVY, radius_px=4))
s.add(text(116, 176, 790, 66, anchor="middle",
           runs=[[{"t": "تز: ", "size": 12, "color": GOLD, "weight": "black"},
                  {"t": "WTO جانشین حقوقی گات نیست، ", "size": 12, "color": PAPER, "weight": "semibold"},
                  {"t": "بلکه «تأسیس مجدد همراه با تداوم» است", "size": 12, "color": GOLD_L, "weight": "black"},
                  {"t": ": قواعد کهن ماندند، شخصیت حقوقی و دامنه و ضمانت اجرا دگرگون شد.",
                   "size": 12, "color": PAPER}]], size=12, align="right", lh=1.7))

s.add(line(96, 254, 926, 254, color=GREY, sw=0.7))
PAIRS = [("تداوم قواعد", "CONTINUITY", TEAL,
          "GATT 1947 در قالب GATT 1994 ادامه یافت؛ اصول، رویه و تفسیرها منتقل شد."),
         ("شخصیت حقوقی نو", "NEW LEGAL PERSONALITY", NAVY,
          "WTO شخصیت حقوقی مستقل، ارکان دائمی و حقوق مصونیت دارد."),
         ("ساختار نهادی نو", "INSTITUTIONAL CHANGE", NAVY,
          "اجلاس وزیران، شورای عمومی، هیئت‌های رسیدگی و دبیرخانه."),
         ("گسترش قلمرو", "EXPANDED SCOPE", GOLD,
          "خدمات، مالکیت فکری، کشاورزی، استانداردها و بازبینی سیاست تجاری.")]
for i, (name, en, col, body) in enumerate(PAIRS):
    x = 96 + (3 - i) * 212
    y = 266
    s.add(rect(x, y, 196, 138, fill=PAPER, radius_px=3, stroke=GREY, sw=0.7))
    s.add(rect(x, y + 132, 196, 6, fill=col))
    s.add(text(x + 14, y + 12, 168, 22, s=name, size=12.6, color=INK,
               weight="extrabold", align="right", lh=1.3))
    s.add(text(x + 14, y + 34, 168, 14, s=en, size=6.8, color=col, weight="bold",
               align="right", lh=1.0))
    s.add(text(x + 14, y + 54, 168, 84, s=body, size=8.9, color="#48525F",
               align="right", lh=1.55))

s.add(rect(96, 424, 830, 62, fill=PAPER, radius_px=4, stroke=TEAL, sw=0.9))
s.add(text(116, 432, 790, 48, anchor="middle",
           runs=[[{"t": "دلیل حقوقی:  ", "weight": "bold", "color": TEAL, "size": 10.4},
                  {"t": "بند ۱ تعریف «گات ۱۹۹۴» در پیوست ۱A موافقت‌نامه‌ی مراکش، گات ۱۹۴۷ و "
                        "کل اسناد اجرایی آن را در بر می‌گیرد؛ پس تداوم، نتیجه‌ی صریح متن است، "
                        "نه فرض تحلیلی.",
                   "size": 10.4, "color": INK}]], size=10.4, align="right", lh=1.55))
s.add(source("منبع: Marrakesh Agreement Establishing the WTO, Annex 1A — GATT 1994, para. 1(a); Arts. II & XI."))
s.notes = ("قلب ارائه. تداوم را با بند ۱ تعریف «گات ۱۹۹۴» در پیوست 1A مستند کنید "
           "(نه با ماده‌ی XI که ماده‌ی عضویت است)؛ تحول را با شخصیت حقوقی و ارکان. "
           "جمله‌ی کلیدی: «قواعد کهنه، در بدنی نو».")
SLIDES.append(s)

# ===========================================================================
# 09 — institutional architecture
# ===========================================================================
s = Slide("s09", PAPER)
s.meta["title"] = "معماری نهادی"
s.add(rect(0, 0, W, H, fill=PAPER))
s.add(topbar("INSTITUTIONAL ARCHITECTURE"))
s.add(kicker("ساختار رسمی بر پایه‌ی ماده‌ی IV", 926, 66))
s.add(text(206, 84, 720, 36, s="چه کسی بر تجارت جهانی نظارت می‌کند؟", size=24,
           color=INK, weight="extrabold", align="right", lh=1.2))
s.add(text(206, 122, 720, 20,
           s="سه لایه‌ی تصمیم‌گیری، دو نهاد با «کلاه‌های متفاوت» و یک دبیرخانه‌ی اجرایی.",
           size=9.6, color=GREY_T, align="right", lh=1.4))
s.add(line(926, 150, 866, 150, color=GOLD, sw=2.2))


def tier(cx, cy, w, h, lbl, fa, fill):
    """One flat bar with a darker end-cap: no seams, prints clean."""
    x0, y0 = cx - w / 2, cy - h / 2
    return [rect(x0, y0, w, h, fill=fill),
            rect(x0 + w - 18, y0, 18, h, fill=NAVY, op=0.28),
            text(x0 + 26, y0 + 8, w - 60, 20, s=lbl, size=11.4, color=PAPER,
                 weight="bold", align="center", lh=1.0),
            text(x0 + 26, y0 + 26, w - 60, 16, s=fa, size=8.6,
                 color="#DCE6EE", align="center", lh=1.0)]


s.add(tier(468, 190, 470, 44, "Ministerial Conference", "اجلاس وزیران — هر دو سال", NAVY))
s.add(line(468, 212, 468, 224, color=GOLD, sw=1.6))
s.add(tier(468, 242, 380, 40, "General Council", "شورای عمومی — ژنو", TEAL))
s.add(line(468, 262, 468, 282, color="#C9C2B6", sw=1.1))
s.add(line(288, 282, 648, 282, color="#C9C2B6", sw=1.1))
for xx in (288, 468, 648):
    s.add(line(xx, 282, xx, 296, color="#C9C2B6", sw=1.1))
COUNCILS = [(288, "Council for Trade in Goods", "شورای کالا"),
            (468, "Council for Trade in Services", "شورای خدمات"),
            (648, "Council for TRIPS", "شورای مالکیت فکری")]
for cx, en, fa in COUNCILS:
    s.add(rect(cx - 96, 298, 192, 54, fill=NAVY2, radius_px=3))
    s.add(rect(cx - 96, 348, 192, 4, fill=GOLD))
    s.add(text(cx - 90, 308, 180, 20, s=en, size=7.4, color=PAPER, weight="bold",
               align="center", lh=1.15))
    s.add(text(cx - 90, 332, 180, 16, s=fa, size=8.4, color=GOLD_L,
               align="center", lh=1.0))
SIDEB = [("DSB", "هیئت حل اختلاف", "شورای عمومی در نقش رسیدگی"),
         ("TPRB", "بازبینی سیاست تجاری", "شورای عمومی در نقش بازبینی"),
         ("Committees", "کمیته‌ها و کارگروه‌ها", "عضویت آزاد برای همه‌ی اعضا")]
yy = 186
for abbr, fa, note in SIDEB:
    s.add(rect(768, yy, 158, 52, fill=NAVY, radius_px=2))
    s.add(text(776, yy + 6, 142, 16, s=abbr, size=8.8, color=GOLD_L,
               weight="black", align="center", lh=1.0))
    s.add(text(776, yy + 22, 142, 14, s=fa, size=7.2, color=PAPER,
               align="center", lh=1.0))
    s.add(text(776, yy + 37, 142, 12, s=note, size=6.2, color="#9FAEBD",
               align="center", lh=1.0))
    yy += 58
s.add(rect(768, 360, 158, 52, fill=IVORY, radius_px=3, stroke=GREY, sw=0.7))
s.add(text(776, 366, 142, 14, s="Secretariat", size=7.6, color=TEAL,
           weight="bold", align="center", lh=1.0))
s.add(text(782, 382, 130, 26,
           s="دبیرخانه: پشتیبانی فنی و اداری، بدون اختیار تصمیم‌گیری",
           size=6.6, color="#48525F", align="center", lh=1.3))

# decision rule strip under the chart
s.add(rect(96, 380, 646, 50, fill=IVORY, radius_px=3, stroke=GREY, sw=0.6))
s.add(text(112, 380, 614, 50, anchor="middle",
           runs=[[{"t": "قاعده‌ی تصمیم:  ", "weight": "bold", "color": TEAL, "size": 9.0},
                  {"t": "اجماع، و رأی‌گیری تنها به‌عنوان راه‌حل آخر (ماده‌ی IX) — "
                        "همین قاعده، هم مشروعیت می‌دهد و هم بن‌بست می‌آفریند.",
                   "size": 9.0, "color": INK}]], size=9.0, align="right", lh=1.5))

s.add(line(96, 442, 926, 442, color=GREY, sw=0.7))
s.add(rect(96, 450, 830, 52, fill=PAPER, radius_px=4, stroke=TEAL, sw=0.8))
s.add(text(112, 456, 798, 42,
           runs=[[{"t": "نکته‌ی حقوقی:  ", "weight": "bold", "color": TEAL, "size": 9.8},
                  {"t": "DSB و TPRB نهادهای جداگانه نیستند؛ همان شورای عمومی‌اند که در ترکیب و "
                        "وظایف متفاوت جلسه می‌گذارند — «یک نهاد، سه کلاه». همین تمرکز، "
                        "تصمیم‌گیری را سریع و بحران را بنیادی می‌کند.",
                   "size": 9.8, "color": INK}]], size=9.8, align="right", lh=1.5))
s.add(source("منبع: Marrakesh Agreement, Art. IV; WTO organs chart."))
s.notes = ("روی «یک نهاد، سه کلاه» تأکید کنید: DSB و TPRB نهاد جداگانه نیستند. "
           "دبیرخانه قدرت تصمیم‌گیری ندارد — این نکته در بحث بحران اهمیت دارد.")
SLIDES.append(s)

# ===========================================================================
# 10 — the legal package, compared
# ===========================================================================
s = Slide("s10", IVORY)
s.meta["title"] = "چهار رکن حقوقی"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(topbar("THE LEGAL PACKAGE"))
s.add(kicker("مقایسه", 926, 66))
s.add(text(206, 84, 720, 40, s="چهار رکن حقوقی تجارت چندجانبه", size=24, color=INK,
           weight="extrabold", align="right", lh=1.2))
s.add(text(206, 122, 720, 20,
           s="هر رکن یک حوزه، یک قلمرو و یک کارکرد؛ اما اجرای هر سه، در گروی رکن چهارم است.",
           size=9.4, color=GREY_T, align="right", lh=1.4))
s.add(line(926, 150, 866, 150, color=GOLD, sw=2.2))

HDRS = ["موافقت‌نامه", "حوزه‌ی موضوعی", "قلمرو پوشش", "کارکرد اصلی", "اهمیت نهادی"]
COLS = [124, 176, 196, 178, 156]          # sums to 830
xs = []
x = 926
for w_ in COLS:
    x -= w_
    xs.append(x)
s.add(rect(96, 162, 830, 30, fill=NAVY))
for i, (h_, xx) in enumerate(zip(HDRS, xs)):
    s.add(text(xx + 4, 168, COLS[i] - 8, 18, s=h_, size=9, color=PAPER,
               weight="bold", align="center", lh=1.2))
for i in range(1, len(COLS)):
    s.add(line(xs[i - 1], 166, xs[i - 1], 188, color="#33445C", sw=0.6))

ROWS = [("GATT 1994", "کالا", "تعرفه، دسترسی بازار، کشاورزی، یارانه",
         "قاعده‌گذاری پایه‌ی تجارت کالا", "ستون تداوم حقوقی", TEAL),
        ("GATS", "خدمات", "چهار شیوه‌ی عرضه، از مرزگذر تا حضور تجاری",
         "باز کردن تدریجی بازار خدمات", "گسترش به اقتصاد نامشهود", NAVY),
        ("TRIPS", "مالکیت فکری", "حق‌تکثیر، علائم، اختراع، اسرار تجاری",
         "حداقل استانداردهای حمایت", "پیوند تجارت و فناوری", NAVY),
        ("DSU", "حل اختلاف", "مشورت، هیئت، استیناف، اجرا",
         "تضمین اجرای تعهدات", "قدرت اجرایی نظام", GOLD)]
y = 192
for name, dom, scope, func, imp, col in ROWS:
    s.add(rect(96, y, 830, 60, fill=PAPER, stroke=GREY, sw=0.6))
    s.add(rect(920, y, 6, 60, fill=col))
    for i, (c, xx) in enumerate(zip([name, dom, scope, func, imp], xs)):
        s.add(text(xx + 6, y + 8, COLS[i] - 12, 44, s=c,
                   size=10 if i == 0 else 8.4,
                   color=INK if i == 0 else "#48525F",
                   weight="extrabold" if i == 0 else "regular",
                   align="center", lh=1.45, anchor="middle"))
    for i in range(1, len(COLS)):
        s.add(line(xs[i - 1], y + 4, xs[i - 1], y + 56, color="#E4E0D9", sw=0.6))
    y += 60
s.add(rect(96, 448, 830, 58, fill=PAPER, radius_px=4, stroke=TEAL, sw=0.8))
s.add(text(112, 450, 798, 52, anchor="middle",
           runs=[[{"t": "تعهد واحد:  ", "weight": "bold", "color": TEAL, "size": 9.6},
                  {"t": "این چهار سند یک بسته‌ی تجزیه‌ناپذیرند؛ عضویت در WTO یعنی پذیرش "
                        "همه‌ی آن‌ها با هم (به‌جز موافقت‌نامه‌های چندجانبه‌ی اختیاری مانند "
                        "خرید دولتی).", "size": 9.6, "color": INK}]], size=9.6,
           align="right", lh=1.5))
s.add(source("منبع: WTO Agreements, Annexes 1A–1C, 2; Marrakesh Agreement."))
s.notes = ("جدول را سطری بخوانید، نه ستونی. نکته‌ی کلیدی: DSU موافقت‌نامه‌ی ماهوی نیست، "
           "بلکه ماشین اجرای سه موافقت‌نامه‌ی دیگر است.")
SLIDES.append(s)

# ===========================================================================
# 11 — DSU flow
# ===========================================================================
s = Slide("s11", PAPER)
s.meta["title"] = "زنجیره‌ی حل اختلاف"
s.add(rect(0, 0, W, H, fill=PAPER))
s.add(topbar("DISPUTE SETTLEMENT"))
s.add(kicker("رویه‌ی حقوقی: از مشورت تا اجرا", 926, 66))
s.add(text(126, 84, 674, 40, s="وقتی دولت‌ها بر سر قواعد اختلاف دارند", size=24,
           color=INK, weight="extrabold", align="right", lh=1.2))
s.add(text(126, 122, 700, 20,
           s="ترتیب حقوقی مراحل در تفاهم‌نامه‌ی حل اختلاف (DSU)؛ مرحله‌ی استیناف امروز معلق است.",
           size=9.4, color=GREY_T, align="right", lh=1.4))
s.add(line(926, 150, 866, 150, color=GOLD, sw=2.2))

FLOW = [("۱", "مشورت", "Consultation", "۶۰ روز؛ تلاش برای حل دوستانه", NAVY),
        ("۲", "هیئت رسیدگی", "Panel", "گزارش حقوقی؛ امکان میانجی‌گری مدیرکل", NAVY),
        ("۳", "تصویب گزارش", "Adoption", "اجماع معکوس: تصویب خودکار", TEAL),
        ("۴", "استیناف", "Appeal", "بحران: بدون عضو، عملاً معلق", RED),
        ("۵", "اجرا", "Implementation", "مهلت معقول، جبران یا اقدام تلافی‌جویانه", TEAL)]
# RTL: step 1 sits at the RIGHT edge, step 5 at the left — the chain reads
# right-to-left like the rest of the deck. The margins are mirrored too, so
# the chain occupies x = 34 .. 34 + 5*bw + 4*gap.
bw, gap = 150, 17
x_right = W - 34                      # 926
x_start = x_right - (5 * bw + 4 * gap)  # left edge of the chain (34)
for i, (num, fa, en, note, col) in enumerate(FLOW):
    x = x_right - bw - i * (bw + gap)
    s.add(rect(x, 168, bw, 132, fill=PAPER, radius_px=4,
               stroke=RED if col == RED else GREY,
               sw=1.2 if col == RED else 0.7))
    s.add(rect(x, 168, bw, 30, fill=col, radius_px=0))
    s.add(text(x + 8, 172, 20, 18, s=num, size=10, color=PAPER, weight="black",
               align="right", lh=1.0))
    s.add(text(x + 8, 172, bw - 16, 18, s=en.upper(), size=6.8, color=PAPER,
               weight="bold", align="center", lh=1.0))
    s.add(text(x + 8, 204, bw - 16, 20, s=fa, size=11.4, color=INK,
               weight="extrabold", align="center", lh=1.2))
    s.add(text(x + 8, 232, bw - 14, 62, s=note, size=8.6,
               color=RED if col == RED else "#48525F", align="center", lh=1.45))
    if i < 4:                          # arrow on the LEFT of each box (flow RTL)
        x_end = x - gap
        s.add(poly([(x_end + 4, 234), (x_end - 3, 219), (x_end - 3, 249)],
                   fill="#B9B2A6"))

# timeline under the chain: runs right (step 1) to left (step 5)
TY = 308
s.add(line(x_start + 12, TY, x_right, TY, color=GREY, sw=0.7))
s.add(poly([(x_start + 12, TY), (x_start + 26, TY - 5), (x_start + 26, TY + 5)],
           fill="#B9B2A6"))
# the crisis marker points at step 4 (استیناف), which sits 2nd from the left
crisis_cx = x_right - bw - 3 * (bw + gap) + bw / 2
s.add(line(crisis_cx, 301, crisis_cx, TY, color=RED, sw=0.9))
s.add(text(crisis_cx - 148, TY + 2, 140, 16, s="مرحله‌ی بحران‌زده", size=8.2,
           color=RED, weight="bold", align="right", lh=1.0))

# side notes: alternatives on the RIGHT half, "reverse consensus" on the LEFT
CARD_Y, CARD_H, CARD_W = 338, 128, 404
right_x = x_right - CARD_W
left_x = x_start
s.add(rect(right_x, CARD_Y, CARD_W, CARD_H, fill=IVORY, radius_px=4,
           stroke=GREY, sw=0.7))
s.add(text(right_x + 18, CARD_Y + 8, CARD_W - 36, 18, s="گزینه‌های جایگزین",
           size=9.4, color=TEAL, weight="bold", align="right", lh=1.0))
ALT = ["مسیر MPIA: داوری موقت میان اعضای عضو",
       "ماده‌ی ۲۵ DSU: داوری موردی با توافق طرفین",
       "توسل به هیئت‌های منطقه‌ای و توافق‌های تجاری"]
yy = CARD_Y + 38
for a in ALT:
    s.add(bullet_dot(right_x + 22, yy + 7, 2.4, TEAL))
    s.add(text(right_x + 32, yy, CARD_W - 56, 26, s=a, size=8.4,
               color="#48525F", align="right", lh=1.4))
    yy += 32

s.add(rect(left_x, CARD_Y, CARD_W, CARD_H, fill=IVORY, radius_px=4,
           stroke=GREY, sw=0.7))
s.add(text(left_x + 18, CARD_Y + 8, CARD_W - 36, 18, s="چرا اجماع معکوس مهم است",
           size=9.4, color=TEAL, weight="bold", align="right", lh=1.0))
s.add(text(left_x + 18, CARD_Y + 32, CARD_W - 36, 86,
           s="برخلاف گات، گزارش هیئت رسیدگی خودبه‌خود الزام‌آور می‌شود مگر همه‌ی اعضا "
             "به رد آن رأی دهند. همین قاعده، WTO را از یک باشگاه دیپلماتیک به نظامی "
             "با ضمانت اجرا تبدیل کرد.",
           size=8.4, color="#48525F", align="right", lh=1.5))
# note that the kicker/title keep their right alignment (already RTL)
s.add(source("منبع: DSU, Arts. 4, 6, 16, 17, 21, 22, 25; WTO dispute settlement gateway."))
s.notes = ("ترتیب حقوقی را دقیق بگویید. مرحله‌ی ۴ را «معلق» معرفی کنید، نه فعال — این "
           "تفاوت مهمی است که اعتبار ارائه را می‌سازد.")
SLIDES.append(s)

# ===========================================================================
# 12 — Appellate Body crisis
# ===========================================================================
s = Slide("s12", IVORY)
s.meta["title"] = "بحران رکن استیناف"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(img(CHAIR, 604, 0, 356, H, mode="cover", focus=(0.6, 0.5)))
s.add(rect(604, 0, 356, H, fill=NAVY, op=0.28))
s.add(rect(0, 0, W, 7, fill=RED))
s.add(text(34, 24, 520, 16, s="SPECIAL REPORT  ·  APPELLATE BODY", size=9.5,
           color=RED, weight="bold", align="left", lh=1.0))
s.add(text(46, 44, 530, 84, s="بحران در قلب نظام\nحل اختلاف تجارت جهانی", size=24,
           color=INK, weight="extrabold", align="right", lh=1.42))
s.add(text(46, 140, 500, 46,
           s="از دسامبر ۲۰۱۹، ایالات متحده انتصاب اعضای هیئت استیناف را مسدود کرد؛ "
             "از ۳۰ نوامبر ۲۰۲۰، این نهاد هیچ عضوی ندارد.",
           size=9.6, color="#48525F", align="right", lh=1.5))
s.add(line(566, 196, 500, 196, color=RED, sw=2.2))

STATS = [("۰", "عضو فعال هیئت استیناف", RED),
         ("۳۴", "اعلام استیناف معلق — نوامبر ۲۰۲۵", RED),
         ("۶۱", "عضو MPIA — مارس ۲۰۲۶", TEAL)]
for i, (n, lab, col) in enumerate(STATS):
    x = 46 + (2 - i) * 174
    s.add(rect(x, 200, 164, 82, fill=PAPER, radius_px=3, stroke=GREY, sw=0.7))
    s.add(text(x + 12, 206, 140, 44, s=n, size=32, color=col, weight="black",
               align="right", lh=1.0))
    s.add(text(x + 12, 250, 140, 26, s=lab, size=7.6, color="#48525F",
               align="right", lh=1.3))

CHAIN = [("انسداد انتصاب", "۲۰۱۷–۲۰۲۰"),
         ("از دست رفتن حد نصاب", "دسامبر ۲۰۱۹"),
         ("استیناف در خلأ", "۳۴ پرونده معلق"),
         ("MPIA به‌عنوان جانشین موقت", "۲۰۲۰ به بعد"),
         ("فرسایش الزام‌آوری", "پیامد نهادی")]
yy = 312
for i, (a, b) in enumerate(CHAIN):
    s.add(rect(46, yy, 258, 32, fill=NAVY if i < 3 else TEAL, radius_px=2))
    s.add(text(56, yy, 238, 32,
               runs=[[{"t": a, "size": 8.4, "color": PAPER, "weight": "bold"}],
                     [{"t": b, "size": 7.0, "color": "#AEBCCA"}]],
               size=8.4, color=PAPER, align="right", lh=1.45,
               anchor="middle"))
    if i < 4:
        s.add(line(175, yy + 32, 175, yy + 38, color="#C9C2B6", sw=1.0))
    yy += 38
s.add(text(330, 296, 236, 150,
           runs=[[{"t": "پیامد:  ", "weight": "bold", "color": RED, "size": 9.4},
                  {"t": "کشوری که در مرحله‌ی هیئت رسیدگی برنده می‌شود، رأی الزام‌آور "
                        "نمی‌گیرد. «استیناف به خلأ» یعنی یک حق پیروزی بدون ضمانت اجرا؛ "
                        "و این دقیقاً همان چیزی است که WTO را از گات متمایز می‌کرد.",
                   "size": 9.4, "color": INK}]], size=9.4, align="right", lh=1.6))
s.add(rect(330, 450, 236, 48, fill=RED, radius_px=3, op=0.12))
s.add(text(340, 456, 216, 36,
           s="MPIA جانشین کامل نیست: آمریکا عضو آن نیست.",
           size=8.6, color=RED, weight="bold", align="right", lh=1.4))
s.add(rect(604, H - 34, 356, 34, fill="#0A1524", op=0.72))
s.add(text(620, H - 24, 328, 20,
           s="تصویر: بازسازی مفهومی صحن خالی مذاکرات — تصویر تولیدی",
           size=6.6, color="#E4DED6", align="right", lh=1.0))
s.notes = ("لحن این اسلاید خبری-تحلیلی است. سه عدد را جدا بخوانید. تأکید کنید MPIA فقط "
           "میان طرفین عضو کار می‌کند و جایگزین نهاد نیست.")
SLIDES.append(s)

# ===========================================================================
# 13 — performance, data
# ===========================================================================
s = Slide("s13", PAPER)
s.meta["title"] = "عملکرد در اعداد"
s.add(rect(0, 0, W, H, fill=PAPER))
s.add(topbar("PERFORMANCE  —  THE NUMBERS"))
s.add(kicker("داده‌ها با تاریخ و منبع", 926, 66))
s.add(text(206, 84, 720, 40, s="آیا WTO تجارت جهانی را متحول کرد؟", size=24,
           color=INK, weight="extrabold", align="right", lh=1.2))
s.add(text(206, 122, 720, 20,
           s="چهار شاخص کلیدی با تاریخ و منبع؛ رشد تجارت در ۲۰۲۶ و ۲۰۲۷ پیش‌بینی است.",
           size=9.4, color=GREY_T, align="right", lh=1.4))
s.add(line(926, 150, 866, 150, color=GOLD, sw=2.2))

KPI = [("۱۶۶", "عضو از اوت ۲۰۲۴", "۹۸٪ تجارت جهانی", TEAL),
       ("۳۴.۶۵", "تریلیون دلار تجارت کالا و خدمات، ۲۰۲۵", "+۷٪ نسبت به ۲۰۲۴", NAVY),
       ("۲۶.۲۶", "تریلیون دلار صادرات کالا، ۲۰۲۵", "+۷٪ نسبت به ۲۰۲۴", NAVY),
       ("۹.۵۶", "تریلیون دلار صادرات خدمات، ۲۰۲۵", "+۸٪ نسبت به ۲۰۲۴", GOLD)]
for i, (n, lab, note, col) in enumerate(reversed(KPI)):
    x = 926 - 210 - i * 212
    s.add(rect(x, 164, 200, 92, fill=IVORY, radius_px=3, stroke=GREY, sw=0.7))
    s.add(rect(x, 164, 200, 4, fill=col))
    s.add(text(x + 12, 172, 176, 34, s=n, size=26, color=col, weight="black",
               align="right", lh=1.0))
    s.add(text(x + 12, 210, 176, 26, s=lab, size=7.2, color="#48525F",
               align="right", lh=1.3))
    s.add(text(x + 12, 236, 176, 16, s=note, size=6.8, color=GREY_T,
               align="right", lh=1.0))

# bar chart: merchandise trade volume growth
s.add(text(520, 274, 406, 18, s="رشد حجم تجارت کالا (درصد سالانه)", size=9.2,
           color=INK, weight="bold", align="right", lh=1.0))
BARS = [("۲۰۲۲", 2.7), ("۲۰۲۳", -1.2), ("۲۰۲۴", 2.9), ("۲۰۲۵", 4.6),
        ("۲۰۲۶p", 3.9), ("۲۰۲۷p", 4.1)]
zero_y, unit = 428, 17
x0 = 866
for i, (lab, v) in enumerate(BARS):
    x = x0 - 68 - i * 62
    h = abs(v) * unit
    top = zero_y - h if v >= 0 else zero_y
    col = TEAL if i >= 3 else "#9DB4C0"
    if v < 0:
        col = RED
    s.add(rect(x, top, 40, h, fill=col, radius_px=1))
    sign = "+" if v > 0 else "−"
    lbl = "\u202A" + sign + str(abs(v)).replace(".", "٫") + "\u202C"
    s.add(text(x - 8, top - 17 if v >= 0 else top + h * 0.5 - 7, 56, 14, s=lbl,
               size=7.6, color=INK if v >= 0 else PAPER, weight="bold",
               align="center", lh=1.0))
    s.add(text(x - 8, 436, 56, 14, s=lab, size=7.4, color=GREY_T, align="center",
               lh=1.0))
s.add(line(510, zero_y, 880, zero_y, color="#B9B2A6", sw=0.9))

s.add(rect(44, 274, 428, 206, fill=IVORY, radius_px=4, stroke=GREY, sw=0.7))
s.add(text(60, 284, 396, 16, s="خوانش انتقادی", size=9.6, color=RED,
           weight="bold", align="right", lh=1.0))
CRIT = ["گسترش عضویت واقعی است، اما تمرکز تجارت در آسیا و شکاف شمال–جنوب پابرجاست.",
        "رشد تجارت بیشتر نتیجه‌ی زنجیره‌های ارزش و فناوری است، نه صرفاً لیبرال‌سازی حقوقی.",
        "بحران استیناف نشان داد «قدرت حقوقی» و «قدرت اجرایی» یکی نیستند.",
        "دو عضو تازه (کومور و تیمور-لسته، ۲۰۲۴) نشانه‌ی جذابیت نهاد است، نه بازسازی آن."]
yy = 306
for c in CRIT:
    s.add(bullet_dot(456, yy + 6, 2.4, RED))
    s.add(text(60, yy, 392, 40, s=c, size=8.2, color="#48525F", align="right",
               lh=1.45))
    yy += 42
s.add(source("منابع: WTO, Global Trade Outlook and Statistics (مارس و اکتبر ۲۰۲۶)؛ "
             "WT/INF/43/Rev.24 (۲۰۲۴). p = پیش‌بینی."))
s.notes = ("اعداد را با تاریخ بگویید: ۱۶۶ عضو (اوت ۲۰۲۴)، ۳۴٫۶۵ تریلیون دلار (۲۰۲۵). "
           "۲۰۲۶ و ۲۰۲۷ پیش‌بینی‌اند. سپس خوانش انتقادی را مطرح کنید تا اسلاید صرفاً "
           "تبلیغی نشود.")
SLIDES.append(s)

# ===========================================================================
# 14 — three theoretical lenses
# ===========================================================================
s = Slide("s14", IVORY)
s.meta["title"] = "سه نگاه نظری"
s.add(rect(0, 0, W, H, fill=IVORY))
s.add(topbar("THEORETICAL LENSES"))
s.add(kicker("ماتریس مقایسه", 926, 66))
s.add(text(206, 84, 720, 40, s="سه نگاه به قدرت و نهاد در تجارت جهانی", size=24,
           color=INK, weight="extrabold", align="right", lh=1.2))
s.add(text(206, 122, 720, 20,
           s="هر رویکرد چه می‌بیند و تداوم گات در WTO را چگونه توضیح می‌دهد.",
           size=9.4, color=GREY_T, align="right", lh=1.4))
s.add(line(926, 150, 866, 150, color=GOLD, sw=2.2))

ROWS = ["برداشت از قدرت", "نقش نهاد بین‌المللی", "علت همکاری دولت‌ها",
        "تفسیر تداوم گات در WTO"]
COLS = [("واقع‌گرایی", "REALISM", NAVY),
        ("نهادگرایی لیبرال", "LIBERAL INSTITUTIONALISM", TEAL),
        ("رویکرد انتقادی", "CRITICAL APPROACH", GOLD)]
LABW, RIGHT = 118, 926
COL_R0, COL_R1 = 96, RIGHT - LABW - 6          # columns occupy this band
cw = (COL_R1 - COL_R0 - 2 * 6) / 3
def colx(i):
    return COL_R1 - (i + 1) * cw - i * 6
rowh = 58
# header
s.add(rect(RIGHT - LABW, 164, LABW, 46, fill=INK, radius_px=2))
s.add(text(RIGHT - LABW, 176, LABW, 22, s="محور مقایسه", size=8.6, color=GOLD_L,
           weight="bold", align="center", lh=1.0))
for i, (name, en, col) in enumerate(COLS):
    x = colx(i)
    s.add(rect(x, 164, cw, 46, fill=col, radius_px=2))
    s.add(text(x + 10, 170, cw - 20, 20, s=name, size=11.4, color=PAPER,
               weight="extrabold", align="right", lh=1.0))
    s.add(text(x + 10, 190, cw - 20, 14, s=en, size=6.4, color="#F2E6D2",
               weight="bold", align="right", lh=1.0))

CELL = [["قدرت مادی؛ ساختار آنارشیک", "منافع مشترک و اطلاعات ناقص",
         "سرمایه و سلسله‌مراتب مرکز‑پیرامون"],
        ["تابع قدرت؛ نهاد بی‌اثر یا ابزاری", "کاهنده‌ی هزینه و سازنده‌ی اعتماد",
         "میدان بازتولید نابرابری"],
        ["ترس از پاسخ متقابل و هزینه‌ی خروج", "قواعد پایدار و نظارت متقابل",
         "رضایت ساختگی و اجماع تحمیلی"],
        ["تداوم، نتیجه‌ی منافع قدرت‌ها", "تداوم، نتیجه‌ی مسیر وابسته",
         "تداوم، نتیجه‌ی سلطه‌ی گفتمان"]]
for r, row_name in enumerate(ROWS):
    y = 216 + r * rowh
    s.add(rect(RIGHT - LABW, y, LABW, rowh - 6, fill=PAPER, stroke=GREY, sw=0.6))
    s.add(text(RIGHT - LABW + 6, y + 2, LABW - 12, rowh - 10, s=row_name,
               size=8.0, color=INK, weight="bold", align="right", lh=1.35,
               anchor="middle"))
    for i in range(3):
        x = colx(i)
        s.add(rect(x, y, cw, rowh - 6, fill=PAPER, stroke=GREY, sw=0.6))
        s.add(text(x + 10, y + 2, cw - 20, rowh - 10, s=CELL[r][i], size=8.4,
                   color="#48525F", align="right", lh=1.4, anchor="middle"))
s.add(rect(96, 470, 830, 32, fill=NAVY, radius_px=2))
s.add(text(112, 476, 798, 22,
           s="جمع‌بندی: هیچ‌یک از سه خوانش به‌تنهایی کافی نیست؛ تداوم گات هم منفعتی است، هم مسیری، هم ساختاری.",
           size=8.8, color=GOLD_L, weight="medium", align="right", lh=1.2))
s.add(source("منبع: ادبیات نظری حقوق و روابط بین‌الملل اقتصادی؛ تدوین نویسنده."))
s.notes = ("ماتریس را ستونی بخوانید، نه سطری. بگویید کدام خوانش برای توضیح بحران استیناف "
           "قوی‌تر است (واقع‌گرایی) و کدام برای توضیح تداوم (نهادگرایی).")
SLIDES.append(s)

# ===========================================================================
# 15 — Iran case study
# ===========================================================================
s = Slide("s15", NAVY)
s.meta["title"] = "مطالعه‌ی موردی ایران"
s.add(rect(0, 0, W, H, fill=NAVY))
s.add(rect(0, 0, W, 7, fill=GOLD))
s.add(text(34, 24, 420, 16, s="CASE STUDY  ·  IRAN", size=9.5, color=GOLD_L,
           weight="bold", align="left", lh=1.0))
s.add(text(40, 46, 530, 76, s="ایران و معمای ادغام\nدر نظام تجارت جهانی", size=25,
           color=PAPER, weight="extrabold", align="right", lh=1.34))
s.add(line(566, 138, 506, 138, color=GOLD, sw=2.2))
s.add(text(40, 148, 520, 34,
           s="بزرگ‌ترین اقتصاد بیرون از WTO که ۳۰ سال در آستانه‌ی مذاکره مانده است.",
           size=9.6, color="#B9C2CE", align="right", lh=1.45))

MAPBOX = (582, 96, 926, 386)
_mp = map_png((0, 0, MAPBOX[2] - MAPBOX[0], MAPBOX[3] - MAPBOX[1]), NAVY,
              "/tmp/_map_iran.png", lon0=24, lon1=78, lat0=18, lat1=48)
s.add(img(_mp, MAPBOX[0], MAPBOX[1], MAPBOX[2] - MAPBOX[0],
          MAPBOX[3] - MAPBOX[1], mode="stretch"))
_els, proj = region_map(MAPBOX, lon0=24, lon1=78, lat0=18, lat1=48)
# neighbours labels
for lbl, lon, lat in [("Türkiye", 33.5, 39.2), ("Iraq", 43.2, 32.6),
                      ("Afghanistan", 65.5, 34.5), ("Pakistan", 69.5, 29.2),
                      ("Persian Gulf", 51.4, 26.2), ("Caspian Sea", 50.6, 42.4),
                      ("Saudi Arabia", 45.0, 24.0), ("Turkmenistan", 58.5, 40.2)]:
    px, py = proj(lon, lat)
    s.add(text(px - 46, py - 7, 92, 14, s=lbl, size=6.2, color="#7E92AA",
               weight="medium", align="center", lh=1.0))
s.add(circle(*proj(53.4, 32.4), 3.0, fill=PAPER))
s.add(text(proj(53.4, 32.4)[0] - 46, proj(53.4, 32.4)[1] + 5, 92, 14, s="ایران",
           size=8, color=GOLD_L, weight="bold", align="center", lh=1.0))
s.add(rect(596, 398, 334, 40, fill="#0A1524", radius_px=3, op=0.85,
           stroke="#2E4058", sw=0.7))
s.add(text(608, 407, 310, 24,
           s="دروازه‌ی کریدور شمال–جنوب و مسیر شرق–غرب",
           size=8, color=GOLD_L, align="right", lh=1.3))

STEPS = [("۱۹۹۶", "درخواست عضویت", "۱۹ ژوئیه؛ درخواست رسمی دولت"),
         ("۲۰۰۵", "تشکیل کارگروه", "۲۶ مه؛ پس از رفع وتوی آمریکا"),
         ("۲۰۰۹", "یادداشت رژیم تجاری", "نوامبر؛ نخستین سند رسمی"),
         ("۲۰۱۱–۲۰۲۶", "رکود فرایند", "پرسش‌ها بی‌پاسخ؛ مذاکره آغاز نشد"),
         ("۲۰۲۳–۲۵", "چرخش به شرق", "عضویت در SCO و BRICS؛ FTA با EAEU")]
yy = 196
for i, (yr, nm, note) in enumerate(STEPS):
    s.add(text(40, yy, 74, 18, s=yr, size=9.2, color=GOLD, weight="bold",
               align="right", lh=1.0))
    s.add(text(124, yy - 2, 200, 18, s=nm, size=10.2, color=PAPER,
               weight="semibold", align="right", lh=1.0))
    s.add(text(124, yy + 16, 200, 16, s=note, size=7.6, color="#8FA2B8",
               align="right", lh=1.0))
    s.add(line(40, yy + 34, 324, yy + 34, color="#26374E", sw=0.6))
    yy += 44

s.add(rect(40, 424, 300, 66, fill=RED, radius_px=3, op=0.16))
s.add(text(52, 430, 276, 54,
           runs=[[{"t": "موانع: ", "weight": "bold", "color": "#E8927F", "size": 8.6},
                  {"t": "اجماع‌محوری WTO، تعرفه‌های بالا، ناسازگاری قوانین داخلی "
                        "با الزامات WTO و تحریم‌های یک‌جانبه.", "size": 8.6,
                   "color": "#D8DEE7"}]], size=8.6, align="right", lh=1.45))
s.add(source("منابع: WTO accession file — Iran (کارگروه ۲۶ مه ۲۰۰۵)؛ WT/INF/43/Rev.24؛ "
             "خبرگزاری‌های رسمی درباره‌ی FTA ایران–EAEU (مه ۲۰۲۵).", True))
s.notes = ("تأکید بر دقت: ایران از ۲۰۰۵ ناظر است، اما کارگروه هرگز جلسه‌ی مؤثر نداشته. "
           "عضویت در BRICS و SCO جایگزین WTO نیست، مکمل ژئوپلیتیک است.")
SLIDES.append(s)

# ===========================================================================
# 16 — conclusion
# ===========================================================================
s = Slide("s16", NAVY)
s.meta["title"] = "نتیجه و پرسش"
s.add(rect(0, 0, W, H, fill=NAVY))
s.add(img(PORT, 0, 322, W, 218, mode="cover", focus=(0.5, 0.6)))
s.add(rect(0, 322, W, 218, fill=NAVY, op=0.82))
s.add(rect(0, 322, W, 1.6, fill=GOLD, op=0.9))
s.add(rect(0, 0, W, 7, fill=GOLD))
s.add(text(34, 26, 460, 16, s="CONCLUSION  &  DISCUSSION", size=9.5, color=GOLD_L,
           weight="bold", align="left", lh=1.0))
s.add(text(60, 48, 560, 60, s="از تداوم قواعد تا بحران حکمرانی جهانی", size=27,
           color=PAPER, weight="extrabold", align="right", lh=1.24))
s.add(line(596, 116, 540, 116, color=GOLD, sw=2.2))

TRI = [("تداوم", "CONTINUITY", TEAL, "قواعد گات در قلب WTO ماندند"),
       ("تحول", "CHANGE", NAVY2, "شخصیت حقوقی، DSU و دامنه دگرگون شد"),
       ("چالش", "CHALLENGE", RED, "بحران استیناف و فرسایش الزام‌آوری")]
for i, (fa, en, col, note) in enumerate(TRI):
    x = 926 - 214 - i * 216
    s.add(rect(x, 140, 204, 88, fill=col, radius_px=3))
    s.add(text(x + 12, 148, 180, 30, s=fa, size=17, color=PAPER, weight="black",
               align="right", lh=1.0))
    s.add(text(x + 12, 176, 180, 14, s=en, size=6.8, color="#F2E6D2",
               weight="bold", align="left", lh=1.0))
    s.add(text(x + 12, 194, 180, 30, s=note, size=7.8, color="#E8EDF2",
               align="right", lh=1.3))

s.add(rect(60, 246, 860, 50, fill="#0A1524", radius_px=3, op=0.9, stroke=GOLD, sw=0.9))
s.add(text(80, 256, 820, 34,
           runs=[[{"t": "تز پایانی: ", "size": 10.6, "color": GOLD, "weight": "black"},
                  {"t": "WTO میراث‌دار گات است، نه وارث کامل آن؛ و بزرگ‌ترین آزمونش "
                        "امروز، بحران اجراست نه بحران قواعد.", "size": 10.6,
                   "color": PAPER}]], size=10.6, align="right", lh=1.4))
s.add(text(100, 340, 780, 40, s="پرسش پایانی", size=9, color=GOLD_L,
           weight="bold", align="center", lh=1.0))
s.add(text(86, 370, 800, 96, s="آیا نظام تجارت جهانی همچنان می‌تواند\nحاکمیت قانون را بر منطق قدرت تحمیل کند؟",
           size=22, color="FFFFFF", weight="extrabold", align="center", lh=1.55))
s.add(source("منابع: Marrakesh Agreement (1994); DSU; WTO Appellate Body & MPIA documents; "
             "WT/INF/43/Rev.24; WTO Global Trade Outlook & Statistics (2026).", True))
s.notes = ("پایان‌بندی: سه واژه را روی تخته بنویسید — تداوم، تحول، چالش. سپس پرسش نهایی را "
           "به کلاس بدهید و ۲ دقیقه بحث باز کنید.")
SLIDES.append(s)
