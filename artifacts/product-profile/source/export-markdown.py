#!/usr/bin/env python3
"""Writes the plain-text Markdown companions of the product profile from the HTML sources.

  profile.html            -> ../QA-Engine-Product-Profile.md
  profile-ar-en.html      -> ../QA-Engine-Product-Profile-AR-EN.md   (run build-ar-en.py first)

The HTML stays the single source of truth; run this after editing it so the Markdown never drifts.
"""
import html
import pathlib
import re
from html.parser import HTMLParser

HERE = pathlib.Path(__file__).resolve().parent
VOID = {"img", "br", "meta", "link", "hr", "input"}


class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent, self.kids = tag, dict(attrs), parent, []

    @property
    def cls(self):
        return self.attrs.get("class", "").split()

    def text(self):
        out = []
        for k in self.kids:
            if isinstance(k, str):
                out.append(k)
            elif k.tag == "br":
                out.append(" ")
            elif k.tag not in ("style", "script", "svg"):
                out.append(k.text())
        return re.sub(r"\s+", " ", "".join(out)).strip()

    def find_all(self, pred):
        for k in self.kids:
            if isinstance(k, Node):
                if pred(k):
                    yield k
                yield from k.find_all(pred)


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root", [])
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur)
        self.cur.kids.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.kids.append(data)


def md_inline(node):
    """Text with **bold** kept for <b>/<strong>."""
    out = []
    for k in node.kids:
        if isinstance(k, str):
            out.append(k)
        elif k.tag in ("b", "strong"):
            t = k.text()
            out.append(f"**{t}**" if t else "")
        elif k.tag == "br":
            out.append(" ")
        elif k.tag == "span" and "k" in k.cls:
            out.append(f"**{k.text()}**")
        elif "chip" in k.cls:
            out.append(f"[{k.text()}]")
        elif k.tag not in ("style", "script", "svg"):
            out.append(md_inline(k))
    t = re.sub(r"\s+", " ", "".join(out)).strip()
    return re.sub(r"\*\*([^*]*[^*.:،؛])\*\* ?(?=[^\s:.,،;)\]])", r"**\1**: ", t)


def render(node, lines, img_prefix):
    for k in node.kids:
        if isinstance(k, str):
            continue
        c = k.cls
        if k.tag in ("style", "script") or "logo" in c or "run" in c or "gridbg" in c or "bar" in c:
            continue
        if "foot" in c:
            t = k.text()
            note = re.sub(r"\s*\d{2}$", "", t)
            if note and not re.fullmatch(r"(December|ديسمبر) 2026", note):
                lines.append(f"*{note}*")
            continue
        if k.tag == "h1":
            lines.append(f"# {k.text()}")
            lines.append("")
        elif k.tag == "h2":
            lines.append(f"## {k.text()}")
            lines.append("")
        elif k.tag == "h3":
            lines.append(f"### {k.text()}")
            lines.append("")
        elif k.tag == "h4":
            lines.append(f"**{k.text()}**")
        elif {"h1en", "h2en", "h3en"} & set(c):
            lines.append(f"*{k.text()}*")
            lines.append("")
        elif "eyebrow" in c or "num" in c:
            continue
        elif "legend" in c:
            continue
        elif k.tag == "img":
            src = k.attrs.get("src", "").replace("../", img_prefix)
            lines.append(f"![{k.attrs.get('alt', '')}]({src})")
            lines.append("")
        elif k.tag == "svg":
            lines.append("*(diagram: assets/diagrams/lifecycle-ar.svg)*")
        elif k.tag == "table":
            rows = [r for r in k.find_all(lambda n: n.tag == "tr")]
            for i, r in enumerate(rows):
                cells = [md_inline(cn).replace("|", "/") for cn in r.kids if isinstance(cn, Node) and cn.tag in ("td", "th")]
                lines.append("| " + " | ".join(cells) + " |")
                if i == 0:
                    lines.append("|" + "---|" * len(cells))
            lines.append("")
        elif k.tag == "ul":
            for li in k.find_all(lambda n: n.tag == "li"):
                lines.append(f"- {md_inline(li)}")
            lines.append("")
        elif "feat" in c:
            parts = [x for x in k.kids if isinstance(x, Node)]
            label = md_inline(parts[0]) if parts else ""
            chip = next((p.text() for p in parts[1:] if "chip" in p.cls), "")
            lines.append(f"- {label}" + (f" — **{chip}**" if chip else ""))
        elif "ctrl" in c:
            parts = [x for x in k.kids if isinstance(x, Node)]
            lines.append(f"{parts[0].text()}. {md_inline(parts[1])}")
        elif "layer" in c:
            parts = [x for x in k.kids if isinstance(x, Node)]
            lines.append(f"- **{parts[0].text()}**: {parts[1].text()}")
        elif "stat" in c:
            lines.append(f"- {k.find_all(lambda n: n.tag == 'b').__next__().text()} · {md_inline(k.kids[-1]) if isinstance(k.kids[-1], Node) else ''}")
        elif "st" in c:
            lines.append("Status: " + ", ".join(ch.text() for ch in k.find_all(lambda n: 'chip' in n.cls)))
        elif "pill" in c:
            nxt = k.parent.kids[k.parent.kids.index(k) + 1:]
            desc = next((x for x in nxt if isinstance(x, Node)), None)
            lines.append(f"- **{k.text()}**: {desc.text() if desc else ''}")
        elif k.tag == "span" and k.parent is not None and "prov" in k.parent.cls or (
                k.tag == "span" and k.parent is not None and k.parent.tag == "div" and any(
                    isinstance(s, Node) and "pill" in s.cls for s in k.parent.kids)):
            continue
        elif k.tag == "p" or "quote" in c or "cap" in c:
            t = md_inline(k)
            if t:
                lines.append(("> " if "quote" in c else "") + t)
                lines.append("")
        elif k.tag == "div" and (not any(isinstance(x, Node) for x in k.kids)
                                 or any(isinstance(x, str) and x.strip() for x in k.kids)):
            t = md_inline(k)
            if t:
                lines.append(f"- {t}" if k.parent is not None and k.parent.tag == "div" and "pillars" in k.parent.cls else t)
                lines.append("")
        else:
            render(k, lines, img_prefix)


def export(src, dst, title_note):
    t = Tree()
    t.feed((HERE / src).read_text(encoding="utf-8"))
    sections = list(t.root.find_all(lambda n: n.tag == "section"))
    lines = [f"<!-- Generated from source/{src} by source/export-markdown.py. Edit the HTML, not this file. -->", ""]
    for i, s in enumerate(sections, 1):
        if i > 1:
            lines += ["", "---", "", f"<!-- page {i:02d} -->"]
        render(s, lines, "")
        lines.append("")
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    (HERE.parent / dst).write_text(text.strip() + "\n", encoding="utf-8")
    print("wrote", dst, f"({len(sections)} pages)", title_note)


if __name__ == "__main__":
    export("profile.html", "QA-Engine-Product-Profile.md", "")
    export("profile-ar-en.html", "QA-Engine-Product-Profile-AR-EN.md", "")
