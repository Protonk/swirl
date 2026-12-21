"""Check Swirl's local links without a network, Git, or the reading-room cache."""

from functools import lru_cache
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Protonk/swirl/"
FENCES = re.compile(r"^(```|~~~).*?^\1\s*$", re.M | re.S)
LINK = re.compile(r"(?:\]\(|^\[(?!\^)[^\]\n]+\]:[ \t]+)<?([^\s)>]+)", re.M)


def inventory():
    """Use the recorded spelling even on a case-insensitive filesystem."""
    paths = {Path(".")}
    for base, dirs, files in os.walk(ROOT):
        folder = Path(base).relative_to(ROOT)
        dirs[:] = [d for d in dirs if d not in {".git", ".lake", "__pycache__", "node_modules"}
                   and folder / d != Path("reading/cache")]
        paths.update(folder / name for name in files + dirs)
    for row in (ROOT / "reading/SHA256SUMS").read_text().splitlines():
        paths.add(Path("reading/cache") / row.split()[1])
    return paths


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        self.links.extend(value for name, value in attrs if name in ("href", "src") and value)


def links(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    if path.suffix == ".md":
        return LINK.findall(FENCES.sub("", text))
    html = Page()
    html.feed(text)
    return html.links


@lru_cache(None)
def headings(path):
    text = FENCES.sub("", (ROOT / path).read_text(encoding="utf-8"))
    titles = re.findall(r"^#{1,6} +(.+)$", text, re.M)
    return {re.sub(r"[^\w -]", "", h.strip().lower()).replace(" ", "-") for h in titles}


def problem(source, link, known):
    if link.startswith("data:"):
        return
    url = urlsplit(link)
    name = unquote(url.path)
    if url.netloc == "protonk.github.io" and name.startswith("/swirl/"):
        # The Pages workflow stages these files from the offline editions.
        public = name[len("/swirl/"):]
        if not public or public.endswith("/"):
            public += "index.html"
        staged = {
            "after-you/index.html": "figures/after-you/index.html",
            "sky/index.html": "figures/ant-sky/offline/one-ant.html",
            "sky/horizon.jpg": "figures/ant-sky/horizon.jpg",
        }
        target = Path(staged[public]) if public in staged else Path("site") / public
    elif link.startswith((REPO + "blob/main/", REPO + "tree/main/")):
        target = Path(name.split("/", 5)[5])
    elif url.scheme or url.netloc:
        return
    else:
        target = source.parent / name if name else source
    target = Path(os.path.normpath(target))
    if target.parts and target.parts[0] == "..":
        return  # Neighbouring checkouts are optional.
    if target not in known:
        return "missing file or directory"
    if target.suffix == ".md" and url.fragment and unquote(url.fragment) not in headings(target):
        return "missing heading"


class LocalLinks(unittest.TestCase):
    def test_documents_and_players(self):
        known = inventory()
        issues = []
        for path in sorted(known):
            if path.name.endswith((".md", ".html", ".html.in")):
                for link in links(path):
                    error = problem(path, link, known)
                    if error:
                        issues.append(f"{path} → {link} ({error})")
        if issues:
            self.fail("\n".join(issues))


if __name__ == "__main__":
    unittest.main()
