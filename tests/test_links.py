"""Check Swirl's local links without a network or the reading-room cache."""

from functools import lru_cache
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import subprocess
import unittest

from unittest.mock import patch
from urllib.parse import unquote, urlsplit

from swirl.stage import EXTRAS


ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/Protonk/swirl/"
FENCES = re.compile(r"^(```|~~~).*?^\1\s*$", re.M | re.S)
LINK = re.compile(r"(?:\]\(|^\[(?!\^)[^\]\n]+\]:[ \t]+)<?([^\s)>]+)", re.M)


def inventory():
    """Use the recorded spelling even on a case-insensitive filesystem."""
    records = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = set()
    for name in records.decode("utf-8").split("\0"):
        if not name:
            continue
        path = Path(name)
        if (ROOT / path).is_file():
            paths.add(path)
            paths.update(path.parents)
    return paths


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.anchors = set()

    def handle_starttag(self, tag, attrs):
        self.anchors.update(value for name, value in attrs
                            if value and (name == "id" or (tag == "a" and name == "name")))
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


@lru_cache(None)
def anchors(path):
    page = Page()
    page.feed((ROOT / path).read_text(encoding="utf-8"))
    return page.anchors


@lru_cache(None)
def cached_editions():
    rows = (ROOT / "reading/SHA256SUMS").read_text(encoding="utf-8").splitlines()
    return {Path("reading/cache") / row.split()[1] for row in rows}


def player_state(target, url):
    """Recognise routes handled by the players, including encoded paper layouts."""
    fragment = url.fragment
    path = target.as_posix()
    if path in {"site/nine/index.html", "figures/nine/index.html"}:
        return re.fullmatch(r"join(/move)?|rival(/early)?|spare(/(same|twice|broken))?"
                            r"|listen|hand(/s)?", fragment)
    if path == "figures/five-returns/index.html":
        return fragment in {"four", "six"}
    if path in {"figures/pointing/index.html", "site/pointing/index.html"}:
        return fragment == "letter"
    if path in {"figures/busy/index.html", "site/busy/index.html"}:
        match = re.fullmatch(r"busy=([ymfYM]*)&at=([0-9]+)", fragment)
        return match and int(match[2]) <= len(match[1])
    if path == "growth/index.html":
        return re.fullmatch(r"view=(rider|circuits|traffic)(&tag=[0-9]+)?(&tick=[0-9]+)?", fragment)
    if path == "growth/room.html":
        return re.fullmatch(r"lamps(&age=[0-9]+)?|warm=[0-9]+&t=[0-9]+", fragment)
    if path == "growth/turn.html":
        return fragment in {"ask", "current", "boat", "penny"}
    if path == "growth/reunion.html":
        return fragment in {"penny", "picture"}
    if path == EXTRAS["sky/index.html"] and fragment == "apology":
        return True
    # SkyLink.read also accepts a direct #1/ layout without a freehand query.
    if path not in {EXTRAS["sky/index.html"], "site/wells/index.html", "site/freehand/index.html"}:
        return False
    # Paper.unpack in site/freehand/field.js. Check the address format here.
    table = r"[1-9][0-9]*\.[0-9]+(?:\.[1-9][0-9]*\.[1-9][0-9]*)?"
    slip = r"[1-9][0-9]*\.[1-9][0-9]*\.[0-9]+"
    number = r"[0-9]+(?:\.[0-9]+)?"
    return re.fullmatch(rf"1/(?:{table}(?:,{table})*)?/(?:{slip}(?:,{slip})*)?/{number},{number}",
                        fragment)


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
        target = Path(EXTRAS[public]) if public in EXTRAS else Path("site") / public
    elif link.startswith((REPO + "blob/main/", REPO + "tree/main/")):
        target = Path(name.split("/", 5)[5])
    elif url.scheme or url.netloc:
        return
    else:
        target = source.parent / name if name else source
    target = Path(os.path.normpath(target))
    if target.is_absolute():
        return "outside repository"
    if target.parts and target.parts[0] == "..":
        if (source == Path("reports/flight/board/key.md") and len(target.parts) > 2
                and target.parts[1] in {"landfall", "Martingale", "underhand", "BIDDER"}):
            return
        return "outside repository"
    if target in cached_editions() and not url.netloc and source.suffix == ".md":
        return
    if target not in known:
        return "missing file or directory"
    if target.name.endswith((".html", ".html.in")) and url.fragment:
        if unquote(url.fragment) not in anchors(target) and not player_state(target, url):
            return "missing anchor"
    if target.suffix == ".md" and url.fragment and unquote(url.fragment) not in headings(target):
        return "missing heading"


class LocalLinks(unittest.TestCase):
    def test_boundaries(self):
        key = Path("reports/flight/board/key.md")
        self.assertIsNone(problem(key, "../../../../landfall/papers/x.md", set()))
        for source, link in ((key, "../../../../../landfall/papers/x.md"),
                             (key, "../../../../landfal/papers/x.md"),
                             (Path("README.md"), "../landfall/papers/x.md")):
            self.assertEqual(problem(source, link, set()), "outside repository")

    def test_recorded_spelling(self):
        with patch.object(subprocess, "check_output", return_value=b"README.md\0"):
            known = inventory()
        self.assertIn(Path("README.md"), known)
        self.assertNotIn(Path("notes/README.md"), known)
        for link in ("notes/README.md", "readme.md"):
            self.assertEqual(problem(Path("README.md"), link, known), "missing file or directory")

    def test_local_cache_only(self):
        source = Path("notes/FIRST-PASS.md")
        self.assertIsNone(problem(source, "../reading/cache/landfall.pdf#page=3", set()))
        for link in ("../reading/cache/landfal.pdf", REPO + "blob/main/reading/cache/landfall.pdf"):
            self.assertEqual(problem(source, link, set()), "missing file or directory")

    def test_player_and_anchor(self):
        known = inventory()
        sky = "https://protonk.github.io/swirl/sky/?freehand=#1/13.500.13.8//6,1"
        self.assertIsNone(problem(Path("README.md"), sky, known))
        self.assertEqual(problem(Path("README.md"), sky + "x", known), "missing anchor")
        for address, fragment in (("site/return-road/index.html", "agnesi"),
                                  ("figures/five-returns/index.html", "six"),
                                  ("site/pointing/index.html", "letter"),
                                  ("site/nine/index.html", "spare/same"),
                                  ("site/freehand/index.html", "1/13.500.13.8//6,1")):
            page = Path(address)
            self.assertIsNone(problem(page, "#" + fragment, known), address)
            self.assertEqual(problem(page, "#" + fragment + "x", known), "missing anchor")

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
