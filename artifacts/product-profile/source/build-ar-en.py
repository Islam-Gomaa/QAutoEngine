#!/usr/bin/env python3
"""Builds the bilingual (Arabic-English) edition of the QA Engine product profile.

1. Writes the right-to-left Arabic diagrams to ../assets/diagrams/*-ar.svg.
2. Reads profile-ar-en.template.html, inlines those diagrams (so they use the page fonts),
   isolates every Latin run inside Arabic text in <bdi> (correct mixed-direction rendering),
   and writes profile-ar-en.html, which is printed to PDF.
The English edition is not read or changed.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DIAG = HERE.parent / "assets" / "diagrams"

AR_FONT = "QAAr, 'Avenir Next', 'Helvetica Neue', sans-serif"
EN_FONT = "'Avenir Next', 'Helvetica Neue', Helvetica, Arial, sans-serif"


def is_ar(s):
    return re.search(r"[؀-ۿ]", s) is not None


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(xr, y, s, size, weight=400, fill="#0F1B33", anchor_right=True, extra=""):
    """Text whose right edge is at xr (or whose centre is at xr when anchor_right is False)."""
    if is_ar(s):
        anchor = "start" if anchor_right else "middle"
        return (f'<text x="{xr}" y="{y}" direction="rtl" text-anchor="{anchor}" font-size="{size}" '
                f'font-weight="{weight}" fill="{fill}" {extra}>{esc(s)}</text>')
    anchor = "end" if anchor_right else "middle"
    return (f'<text x="{xr}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" font-family="{EN_FONT}" direction="ltr" {extra}>{esc(s)}</text>')


def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{AR_FONT}">\n<defs>{defs}</defs>\n{body}\n</svg>\n')


def marker(mid, color, rev=False):
    path = "M10,0 L0,5 L10,10 z" if rev else "M0,0 L10,5 L0,10 z"
    ref = 2 if rev else 8
    return (f'<marker id="{mid}" viewBox="0 0 10 10" refX="{ref}" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto"><path d="{path}" fill="{color}"/></marker>')


# ---------------------------------------------------------------- lifecycle (right to left)
def lifecycle():
    W = 1140
    m = lambda x, w: W - x - w
    out = []
    groups = [(20, 252, "الفهم"), (284, 476, "التصميم والحوكمة"), (772, 356, "التنفيذ والإثبات")]
    for x, w, label in groups:
        X = m(x, w)
        out.append(f'<rect x="{X}" y="20" width="{w}" height="210" rx="14" fill="#F4F7FC" stroke="#DCE4F0"/>')
        out.append(text(X + w - 20, 50, label, 14, 700, "#1F5FD6"))
    nodes = [
        (40, "01", "Explore", "استكشاف", "للقراءة فقط"),
        (152, "02", "Analyze", "حصر", "الوظائف"),
        (304, "03", "Design", "حالات مبنية", "على التقنيات"),
        (416, "04", "Manage", "إصدارات", "وتتبّع"),
        (528, "05", "Quality Gate", "فحوص", "الجودة"),
        (640, "06", "Review", "الاعتماد", "بيد الفريق"),
        (792, "07", "Plan", "محسَّنة", "وفق المخاطر"),
        (904, "08", "Execute", "تنفيذ", "مضبوط"),
        (1016, "09", "Prove", "أدلة ومراجعة", "وتقارير"),
    ]
    for x, n, title, s1, s2 in nodes:
        X = m(x, 100)
        stroke = 'stroke="#0F1B33" stroke-width="1.6"' if n == "06" else 'stroke="#C9D6EA" stroke-width="1.2"'
        out.append(f'<rect x="{X}" y="96" width="100" height="112" rx="10" fill="#FFFFFF" {stroke}/>')
        r = X + 100 - 13
        out.append(text(r, 118, n, 11, 700, "#8A9BB5"))
        out.append(text(r, 145, title, 13.5 if len(title) > 8 else 15, 700))
        out.append(text(r, 169, s1, 12, 400, "#4A5A74"))
        out.append(text(r, 187, s2, 12, 400, "#4A5A74"))
    tags = [(634, 112, "اعتماد بشري"), (784, 116, "اعتماد الخطة"), (1008, 116, "قرار المراجعة")]
    for x, w, label in tags:
        X = m(x, w)
        out.append(f'<rect x="{X}" y="62" width="{w}" height="22" rx="11" fill="#0F1B33"/>')
        out.append(text(X + w / 2, 77, label, 11, 600, "#FFFFFF", anchor_right=False))
    # arrows between consecutive nodes, flowing right to left
    gaps = [(141, 150), (253, 302), (405, 414), (517, 526), (629, 638), (741, 790), (893, 902), (1005, 1014)]
    for a, b in gaps:
        out.append(f'<line x1="{W - a}" y1="152" x2="{W - b}" y2="152" stroke="#9DB1D1" stroke-width="1.6" marker-end="url(#ah)"/>')
    # feedback loop: from 09 (leftmost) back to 01 (rightmost)
    x9 = W - 1066
    x1 = W - 90
    out.append(f'<path d="M{x9},232 L{x9},276 Q{x9},290 {x9 + 14},290 L{x1 - 14},290 Q{x1},290 {x1},276 L{x1},236" '
               f'stroke="#1F5FD6" stroke-width="1.6" fill="none" stroke-dasharray="5 5" marker-end="url(#ahb)"/>')
    out.append(text(W / 2, 316, "التغطية والنتائج والسجل التاريخي تُغذّي الدورة التالية", 13, 600, "#1F5FD6", anchor_right=False))
    return svg(W, 330, "\n".join(out), marker("ah", "#9DB1D1") + marker("ahb", "#1F5FD6"))


# ---------------------------------------------------------------- how it works (right to left)
def how_it_works():
    W = 1200
    out = []
    out.append('<rect x="0" y="20" width="1200" height="150" rx="12" fill="#F4F7FC"/>')
    out.append(text(W - 18, 46, "فريقك", 14, 700, "#1F5FD6"))
    out.append(text(W - 18, 66, "القرارات والاعتمادات", 11.5, 400, "#4A5A74"))
    out.append('<rect x="0" y="190" width="1200" height="182" rx="12" fill="#0F1B33"/>')
    out.append(text(W - 18, 216, "QA Engine", 13, 700, "#8FB3FF"))
    out.append(text(W - 18, 236, "العمل الآلي", 11.5, 400, "#AFC0DD"))
    team = [
        (130, "01", ["تسجيل التطبيق", "واعتماد المضيف", "المستهدف"]),
        (558, "05", ["الإجابة", "والمراجعة", "واعتماد الحالات"]),
        (772, "07", ["اعتماد", "خطة التنفيذ"]),
        (986, "09", ["مراجعة QC", "المستقلة", "والبتّ فيها"]),
    ]
    engine = [
        (237, "02", ["استكشاف بوضع", "read-only:", "الصفحات", "والحالات", "والنماذج"]),
        (344, "03", ["بناء", "Functional", "Inventory"]),
        (451, "04", ["تصميم الحالات", "وطرح الأسئلة", "حين يغيب", "الدليل"]),
        (665, "06", ["احتساب خطة", "مرجّحة", "بالمخاطر"]),
        (879, "08", ["التنفيذ على", "Workers", "معزولة مع", "الأدلة"]),
        (1093, "10", ["التغطية", "والعيوب", "والتقارير"]),
    ]
    for x, n, lines in team:
        X = W - x - 98
        out.append(f'<rect x="{X}" y="72" width="98" height="88" rx="9" fill="#FFFFFF" stroke="#C9D6EA" stroke-width="1.2"/>')
        r = X + 98 - 11
        out.append(text(r, 91, n, 11, 700, "#1F5FD6"))
        for i, line in enumerate(lines):
            out.append(text(r, 111 + i * 17, line, 12, 600))
    for x, n, lines in engine:
        X = W - x - 98
        out.append(f'<rect x="{X}" y="244" width="98" height="118" rx="9" fill="#16244A" stroke="#2C4677" stroke-width="1.2"/>')
        r = X + 98 - 11
        out.append(text(r, 263, n, 11, 700, "#8FB3FF"))
        for i, line in enumerate(lines):
            out.append(text(r, 282 + i * 16, line, 11.5 if is_ar(line) else 11, 600, "#FFFFFF"))
    mx = lambda x: W - x
    paths = [
        f"M{mx(229)},116 L{mx(286)},116 L{mx(286)},242",
        f"M{mx(336)},296 L{mx(342)},296",
        f"M{mx(443)},296 L{mx(449)},296",
        f"M{mx(550)},296 L{mx(607)},296 L{mx(607)},162",
        f"M{mx(657)},116 L{mx(714)},116 L{mx(714)},242",
        f"M{mx(764)},296 L{mx(821)},296 L{mx(821)},162",
        f"M{mx(871)},116 L{mx(928)},116 L{mx(928)},242",
        f"M{mx(978)},296 L{mx(1035)},296 L{mx(1035)},162",
        f"M{mx(1085)},116 L{mx(1142)},116 L{mx(1142)},242",
    ]
    for d in paths:
        out.append(f'<path d="{d}" stroke="#7F95BA" stroke-width="1.5" fill="none" marker-end="url(#a)"/>')
    return svg(W, 382, "\n".join(out), marker("a", "#7F95BA"))


# ---------------------------------------------------------------- architecture (mirrored)
def architecture():
    W = 1320
    m = lambda x, w: W - x - w
    out = []

    def box(x, y, w, h, fill="#FFFFFF", stroke="#C9D6EA", extra=""):
        out.append(f'<rect x="{m(x, w)}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.2" {extra}/>')
        return m(x, w) + w  # right edge

    def lines(xr, y0, items, step=17):
        for i, (s, size, weight, fill) in enumerate(items):
            out.append(text(xr, y0 + i * step, s, size, weight, fill))

    ink, mut, wht, mutd = "#0F1B33", "#4A5A74", "#FFFFFF", "#AFC0DD"
    r = box(20, 200, 150, 120)
    lines(r - 16, 230, [("فرق ضمان الجودة", 14, 700, ink), ("قادة ومختبِرون", 11.5, 400, mut),
                        ("ومراجعون ومسؤولون", 11.5, 400, mut), ("عبر متصفح الويب", 11.5, 400, mut)], 21)
    r = box(195, 225, 122, 70)
    lines(r - 16, 254, [("Edge proxy", 14, 700, ink), ("مدخل HTTPS", 11.5, 400, mut)], 21)
    out.append(f'<line x1="{W - 171}" y1="260" x2="{W - 193}" y2="260" stroke="#7F95BA" stroke-width="1.5" marker-end="url(#a)"/>')

    r = box(340, 20, 480, 560, fill="#F4F7FC")
    out.append(text(r - 20, 47, "CONTROL PLANE", 12, 700, "#1F5FD6", extra='letter-spacing="1.4"'))
    out.append(f'<line x1="{W - 318}" y1="260" x2="{W - 358}" y2="260" stroke="#7F95BA" stroke-width="1.5" marker-end="url(#a)"/>')
    r = box(360, 62, 440, 356)
    lines(r - 18, 88, [("Platform service", 14, 700, ink), ("Dashboard و REST API والأدوار والصلاحيات", 11.5, 400, mut)], 19)
    mods = [("Applications and environments", "Discovery and inventory"),
            ("Test design and Quality Gate", "Test cases and requirements"),
            ("Planning and optimization", "Orchestrated workflows"),
            ("Job queue and worker registry", "Independent QC"),
            ("Evidence and defects", "Reports and analytics")]
    for i, (a, b) in enumerate(mods):
        y = 120 + i * 48
        for x, w, label in ((376, 204, a), (588, 196, b)):
            X = m(x, w)
            out.append(f'<rect x="{X}" y="{y}" width="{w}" height="40" rx="8" fill="#FFFFFF" stroke="#DCE4F0"/>')
            out.append(text(X + w - 12, y + 25, label, 11.5, 600, ink))
    X = m(376, 408)
    out.append(f'<rect x="{X}" y="364" width="408" height="40" rx="8" fill="#EAF1FF" stroke="#BFD3FA"/>')
    out.append(text(X + 408 - 14, 389, "سياسة الأمان · Approved Hosts · سجل التدقيق · بيانات اعتماد مشفّرة", 11.5, 600, "#1F5FD6"))
    r = box(360, 438, 214, 78)
    lines(r - 18, 466, [("PostgreSQL", 14, 700, ink), ("حالات ذات إصدارات، وعمليات", 11.5, 400, mut),
                        ("تشغيل، وخطط، وسجل تدقيق", 11.5, 400, mut)], 19)
    r = box(586, 438, 214, 78)
    lines(r - 18, 466, [("Evidence store", 14, 700, ink), ("لقطات و DOM وسجلات منقّحة", 11.5, 400, mut),
                        ("ذات بصمة ومحفوظة", 11.5, 400, mut)], 19)
    for x in (467, 693):
        out.append(f'<line x1="{W - x}" y1="419" x2="{W - x}" y2="436" stroke="#7F95BA" stroke-width="1.5" marker-end="url(#a)"/>')
    out.append(text(W - 360, 552, "لا تصل Workers إلى قاعدة البيانات أو إلى الأنظمة", 11.5, 400, mut))
    out.append(text(W - 360, 570, "المستهدفة إلا عبر الضوابط الموضّحة.", 11.5, 400, mut))

    r = box(845, 140, 118, 110)
    lines(r - 16, 168, [("Worker", 14, 700, ink), ("gateway", 14, 700, ink), ("Mutual TLS", 11.5, 400, mut),
                        ("من طرف إلى طرف", 11.5, 400, mut)], 19)
    out.append(f'<path d="M{W - 821},195 L{W - 843},195" stroke="#1F5FD6" stroke-width="1.8" fill="none" marker-start="url(#as)" marker-end="url(#ab)"/>')
    r = box(985, 20, 315, 300, fill="#0F1B33", stroke="#0F1B33")
    out.append(text(r - 20, 47, "تنفيذ معزول", 13, 700, "#8FB3FF"))
    r = box(1005, 62, 275, 80, fill="#16244A", stroke="#2C4677")
    lines(r - 16, 90, [("Web workers", 14, 700, wht), ("Playwright مع Chromium", 11.5, 400, mutd),
                       ("الاستكشاف والحالات الآلية", 11.5, 400, mutd)], 19)
    r = box(1005, 152, 275, 70, fill="#16244A", stroke="#2C4677")
    lines(r - 16, 180, [("API workers", 14, 700, wht), ("سيناريوهات REST مبنية على العقد", 11.5, 400, mutd)], 20)
    r = box(1005, 232, 275, 72, fill="none", stroke="#2C4677", extra='stroke-dasharray="4 4"')
    lines(r - 16, 256, [("لكل Worker شهادة مسجّلة وقدرات معلنة", 11.5, 400, mutd),
                        ("وعقد مهمة واحد في كل مرة، ويفحص", 11.5, 400, mutd),
                        ("Safety Gate كل إجراء", 11.5, 400, mutd)], 18)
    out.append(f'<path d="M{W - 964},195 L{W - 983},195" stroke="#1F5FD6" stroke-width="1.8" fill="none" marker-start="url(#as)" marker-end="url(#ab)"/>')
    r = box(985, 350, 315, 70)
    lines(r - 18, 378, [("Egress proxy", 14, 700, ink), ("لا يمكن الوصول إلا إلى Approved Hosts", 11.5, 400, mut)], 22)
    out.append(f'<line x1="{W - 1142}" y1="321" x2="{W - 1142}" y2="348" stroke="#7F95BA" stroke-width="1.5" marker-end="url(#a)"/>')
    r = box(985, 450, 315, 96, stroke="#0F1B33")
    lines(r - 18, 478, [("تطبيقاتك قيد الاختبار", 14, 700, ink), ("تطبيقات ويب وواجهات REST API", 11.5, 400, mut),
                        ("في بيئات اختبار معتمدة", 11.5, 400, mut)], 20)
    out.append(f'<line x1="{W - 1142}" y1="421" x2="{W - 1142}" y2="448" stroke="#7F95BA" stroke-width="1.5" marker-end="url(#a)"/>')
    r = box(20, 420, 295, 110, stroke="#8A9BB5", extra='stroke-dasharray="5 4"')
    lines(r - 16, 448, [("مزوّد ذكاء اصطناعي اختياري", 14, 700, ink), ("اقتراحات استشارية لتصميم الاختبارات فقط.", 11.5, 400, mut),
                        ("معطّل ما لم يُهيَّأ، ولا يقرّر أي حكم", 11.5, 400, mut), ("ولا يعتمد أي حالة.", 11.5, 400, mut)], 19)
    out.append(f'<path d="M{W - 316},476 L{W - 358},476" stroke="#8A9BB5" stroke-width="1.4" fill="none" stroke-dasharray="5 4"/>')
    defs = marker("a", "#7F95BA") + marker("ab", "#1F5FD6") + marker("as", "#1F5FD6", rev=True)
    return svg(W, 600, "\n".join(out), defs)


# ---------------------------------------------------------------- page build
LATIN = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-./+:' ]*[A-Za-z0-9]|[A-Za-z]")


def wrap_latin(segment):
    def rep(mt):
        s = mt.group(0)
        if s.isdigit():
            return s
        return f"<bdi>{s}</bdi>"
    return LATIN.sub(rep, segment)


def build_page(diagrams):
    tpl = (HERE / "profile-ar-en.template.html").read_text(encoding="utf-8")
    parts = re.split(r"(<[^>]+>)", tpl)
    out, skip = [], 0
    raw_tags = ("style", "svg", "title", "script")
    for p in parts:
        if p.startswith("<"):
            low = p.lower()
            if any(low.startswith(f"<{t}") for t in raw_tags):
                skip += 1
            elif any(low.startswith(f"</{t}") for t in raw_tags):
                skip -= 1
            out.append(p)
        elif skip or "no-bdi" in (out[-1] if out else ""):
            out.append(p)
        else:
            out.append(wrap_latin(p))
    html = "".join(out)
    for name, content in diagrams.items():
        inline = content.replace('<svg xmlns="http://www.w3.org/2000/svg"', '<svg class="diagram" xmlns="http://www.w3.org/2000/svg"')
        html = html.replace(f"<!--DIAGRAM:{name}-->", inline)
    (HERE / "profile-ar-en.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    # how-it-works and architecture are kept for reference; the current edition places only the lifecycle diagram.
    diagrams = {"lifecycle": lifecycle(), "how-it-works": how_it_works(), "architecture": architecture()}
    for name, content in diagrams.items():
        (DIAG / f"{name}-ar.svg").write_text(content, encoding="utf-8")
    build_page(diagrams)
    print("built", ", ".join(f"{n}-ar.svg" for n in diagrams), "and profile-ar-en.html")
