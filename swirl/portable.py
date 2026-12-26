"""Inline the classic scripts and styles used by Swirl's single-file players."""

from html.parser import HTMLParser
from pathlib import Path
import re


class Page(HTMLParser):
    """Read the tags as HTML, independently of the printer's substitutions."""

    def __init__(self, text):
        super().__init__()
        self.external = []
        self.scripts = []
        self.styles = []
        self.body = None
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "stylesheet" in (attrs.get("rel") or "").lower().split():
            self.styles.append(attrs.get("href"))
        if tag == "script":
            if "src" in attrs:
                self.external.append(attrs["src"])
            elif attrs.get("type") != "application/json":
                self.body = ""

    def handle_data(self, data):
        if self.body is not None:
            self.body += data

    def handle_endtag(self, tag):
        if tag == "script" and self.body is not None:
            self.scripts.append(self.body.strip())
            self.body = None


def check_page(text, source=None):
    """A player may link to notes, but must carry its own scripts and styles."""
    page = Page(text)
    if page.external or page.styles:
        raise ValueError(f"external scripts or styles remain: {page.external + page.styles}")
    if source is None:
        return
    template = Page(source.read_text(encoding="utf-8"))
    if len(template.external) != len(page.scripts):
        raise ValueError(f"{source.name} has {len(template.external)} scripts, "
                         f"printed page has {len(page.scripts)}")
    for name, body in zip(template.external, page.scripts):
        code = (source.parent / name).read_text(encoding="utf-8")
        if re.search(r"<!--|</?script\b", code, re.I):
            raise ValueError(f"{name} contains HTML script delimiters, unsafe to inline")
        if code.strip() != body:
            raise ValueError(f"{name} missing, changed or out of order in printed page")


# Accept either quote style and ordinary whitespace. Leave unfamiliar tags for
# check_page to reject. In particular, inlining a deferred script can run it early.
ASSET = re.compile(
    r"""<script\s+(?:type=["']text/javascript["']\s+)?src=["'](?P<js>[^"']+)["']\s*></script>"""
    r"""|<link\s+rel=["']stylesheet["']\s+href=["'](?P<css>[^"']+)["']\s*>"""
)


def inline(source: Path, text: str):
    def replace(match):
        tag = "script" if match["js"] else "style"
        data = (source.parent / (match["js"] or match["css"])).read_text(encoding="utf-8")
        return f"<{tag}>\n{data}</{tag}>"

    page = ASSET.sub(replace, text)
    check_page(page, source)
    return page
