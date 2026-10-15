"""Walk the saved home page HTML in DOM order and print content blocks
(headings, paragraphs, list items, accordion titles, links, images),
including content hidden inside collapsed accordions."""
import sys
import re
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "svg", "template", "head"}
BLOCK = {"h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "summary", "button", "a", "label", "span", "div", "figcaption", "td", "th", "option", "textarea"}


class Walker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.skip = 0
        self.buf = []
        self.out = []
        self.section_depth = None

    def flush(self, tag):
        txt = re.sub(r"\s+", " ", "".join(self.buf)).strip()
        if txt:
            self.out.append((tag, txt))
        self.buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP:
            self.skip += 1
        if self.skip:
            self.stack.append(tag)
            return
        cls = a.get("class", "") or ""
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "summary", "a", "button", "label"):
            self.flush("txt")
        if "data-element_type" in a and ("e-con" in cls.split() or "elementor-section" in cls.split()) and "e-child" not in cls.split() and "elementor-inner-section" not in cls:
            self.flush("txt")
            self.out.append(("SECTION", a.get("data-id", "") + " " + cls[:60]))
        if tag == "img":
            src = a.get("data-src") or a.get("data-lazy-src") or a.get("src", "")
            self.out.append(("IMG", f"{src} | alt={a.get('alt','')}"))
        if tag == "a":
            self.out.append(("LINK", a.get("href", "")))
        if tag in ("input", "textarea", "select"):
            self.out.append(("FIELD", f"{tag} name={a.get('name','')} placeholder={a.get('placeholder','')} type={a.get('type','')}"))
        if tag in ("header", "footer"):
            self.out.append(("REGION", tag))
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if self.skip:
            if tag in SKIP:
                self.skip -= 1
            if self.stack:
                self.stack.pop()
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6", "p", "li", "summary", "a", "button", "label", "div", "span"):
            self.flush(tag)
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)


html = open(sys.argv[1], encoding="utf-8").read()
w = Walker()
w.feed(html)
w.flush("txt")
prev = None
for tag, txt in w.out:
    line = f"[{tag}] {txt}"
    if line != prev:
        print(line)
    prev = line
