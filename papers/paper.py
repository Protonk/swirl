"""Start, typeset or find Swirl papers and their companion briefings."""

import argparse
import os
from pathlib import Path
import re
from shutil import which
import subprocess
import sys
from tempfile import TemporaryDirectory
from typing import NamedTuple
import unicodedata


ROOT = Path(__file__).resolve().parent
if not __package__:
    sys.path.insert(0, str(ROOT.parent))
from papers import printed, triad


START = "<!-- papers -->"
END = "<!-- /papers -->"
ILLUSTRATED = "penny-for-your-thoughts"


def slug(text):
    plain = unicodedata.normalize("NFKD", text.replace("'", "")).encode("ascii", "ignore").decode()
    return re.sub("[^a-z0-9]+", "-", plain.lower()).strip("-")


def entries(root):
    return sorted(p for p in root.glob("*/*.md") if p.stem == p.parent.name)


def manuscripts(root):
    """Keep forwarding notes searchable without printing them."""
    return [p for p in entries(root) if "<!-- moved -->" not in p.read_text(encoding="utf-8").splitlines()]


def briefings(source):
    folder = source.parent / "briefings"
    return sorted(p for p in folder.glob("*.md") if p.name != "README.md")


class Edition(NamedTuple):
    source: Path
    kind: str
    output: Path


def print_source(source):
    """A missing published source must never promote a draft by accident."""
    if source.stem == "begin-again":
        published = source.with_suffix(".published.md")
        if not published.is_file():
            raise ValueError(f"missing published source {published}")
        return published
    return source


def editions(sources):
    """All print targets, including the companion even if its sheets went missing."""
    for source in sources:
        kind = "illustrated" if source.stem == ILLUSTRATED else "paper"
        if kind == "illustrated":
            for path in (source.with_suffix(".tex"), source.parent / "build.py"):
                if not path.is_file():
                    raise ValueError(f"missing illustrated source {path}")
        yield Edition(print_source(source), kind, source.with_suffix(".pdf"))
        folder = source.parent / "briefings"
        if folder.is_dir():
            yield Edition(source, "briefings", folder / "briefings.pdf")


def page_order(source):
    """The companion's Markdown table doubles as the print order."""
    index = source.parent / "briefings" / "README.md"
    rows = re.findall(r"^\| (\d+) \| ([^|]+) \| \[.+?\]\(([\w-]+\.md)\) \|",
                      index.read_text(encoding="utf-8"), re.MULTILINE)
    pages = source.read_text(encoding="utf-8").split("<!-- page break -->")
    expected = [(str(i), page.strip().split("\n")[0].lstrip("# "))
                for i, page in enumerate(pages, 1)]
    if [(n, title) for n, title, _ in rows] != expected:
        raise ValueError(f"match the page numbers and headings in {index} to {source.name}")
    sheets = [index.parent / name for _, _, name in rows]
    if sorted(sheets) != briefings(source):
        raise ValueError(f"list each briefing exactly once in {index}")
    return sheets


def briefing_text(source):
    sheets = page_order(source)
    # Keep every sheet on equal terms, without a separate title page.
    parts = []
    for path in sheets:
        text = path.read_text(encoding="utf-8").strip()
        if not text.startswith("# "):
            raise ValueError(f"missing briefing title in {path}")
        parts.append("#" + text)
    return "\n\n<!-- page break -->\n\n".join(parts)


def new(root, title):
    name = slug(title)
    if not name or len(title.splitlines()) != 1:
        raise ValueError("give a single-line title containing letters or digits")
    body = (root / "TEMPLATE.md").read_text(encoding="utf-8")
    body = body.partition("<!-- Template note -->")[0].rstrip() + "\n"
    source = root / name / (name + ".md")
    source.parent.mkdir()  # A repeated title must never overwrite a draft.
    source.write_text(body.replace("{{title}}", title), encoding="utf-8")
    return source


def find(root, query):
    words = set(slug(query).split("-")) - {""}
    papers = entries(root)
    copies = [copy for p in papers if (copy := print_source(p)) != p]
    for source in papers + copies + [sheet for p in papers for sheet in briefings(p)]:
        text = source.read_text(encoding="utf-8")
        tokens = set(slug(source.stem + " " + text).split("-"))
        if all(word in tokens or word + "s" in tokens for word in words):
            title = text.partition("\n")[0].removeprefix("# ")
            if source.parent.name == "briefings":
                title += " (briefing)"
            if source.name.endswith(".published.md"):
                title += " (published source)"
            elif source != print_source(source):
                title += " (draft)"
            yield source, title


def catalogue(root):
    index = (root / "README.md").read_text(encoding="utf-8")
    prefix, rest = index.split(START)
    _, suffix = rest.split(END)
    rows = ["| Markdown | Reading copy | Opening question |", "|---|---|---|"]
    for source in manuscripts(root):
        lines = source.read_text(encoding="utf-8").splitlines()
        title = lines[0].removeprefix("# ") if lines else ""
        question = next((s[2:] for s in lines if s.startswith("> ")), "")
        if not question.endswith("?"):
            # An epigraph can follow an abstract that opens with the question.
            abstract = next((s for s in lines if s.startswith("**Abstract.** ")), "")
            opening, mark, _ = abstract.removeprefix("**Abstract.** ").partition("?")
            if mark:
                question = opening + mark
        if not title or not lines[0].startswith("# ") or not question:
            raise ValueError(f"{source.name} needs a title and an opening question")
        path = source.relative_to(root)
        pdf = path.with_suffix(".pdf")
        link = f"[PDF]({pdf})" if (root / pdf).is_file() else "Draft"
        printed_source = print_source(source)
        if printed_source != source:
            title += " (draft)"
            link = f"[Published source]({printed_source.relative_to(root)}) · " + link
        if briefings(source):
            link += f" · [Briefings]({path.parent}/briefings/README.md)"
        title = title.replace("|", r"\|")
        question = question.replace("|", r"\|")
        rows.append(f"| [{title}]({path}) | {link} | {question} |")
    return "\n".join((prefix + START, *rows, END + suffix))


def print_tools(engine="xelatex"):
    """Prefer PATH. Also recognize MacTeX and local TinyTeX installations."""
    if not which(engine):
        folders = [Path("/Library/TeX/texbin")]
        for base in (Path.home() / "Library", ROOT.parent / ".tools",
                     ROOT.parents[1] / "Martingale/.tools"):
            folders.extend(base.glob("TinyTeX/bin/*"))
        for folder in folders:
            if (folder / engine).is_file():
                os.environ["PATH"] = str(folder) + os.pathsep + os.environ["PATH"]
                break
    if engine == "pdflatex":
        if not which(engine):
            raise ValueError("the illustrated paper needs pdfLaTeX, see papers/README.md")
        return
    if not which("xelatex") or not which("pandoc"):
        raise ValueError("printing needs Pandoc and XeLaTeX, see papers/README.md")
    if not os.environ.get("OSFONTDIR"):
        folders = [Path("/usr/share/fonts/truetype/dejavu"), Path("/Library/Fonts"),
                   Path.home() / "Library/Fonts"]
        folders.extend(Path("/Applications").glob(
            "SageMath*.app/Contents/Frameworks/Sage.framework/Versions/Current/"
            "local/lib/python*/site-packages/matplotlib/mpl-data/fonts/ttf"))
        for folder in folders:
            if all((folder / f"DejaVuSansMono{face}.ttf").is_file()
                   for face in ("", "-Bold", "-Oblique", "-BoldOblique")):
                os.environ["OSFONTDIR"] = str(folder)
                break


def render(edition):
    """Produce a candidate without touching any published files."""
    source = edition.source
    if edition.kind == "illustrated":
        print_tools("pdflatex")
        with TemporaryDirectory() as directory:
            output = Path(directory) / "illustrated.pdf"
            result = subprocess.run([sys.executable, str(source.parent / "build.py"),
                                     "--output", str(output)], capture_output=True)
            if result.returncode:
                detail = (result.stdout[-1200:] + result.stderr).decode(errors="replace")
                raise ValueError(f"illustrated paper needs ReportLab and pdfLaTeX\n{detail}")
            return output.read_bytes()

    print_tools()
    if __package__:
        from .reading_copy import render_paper
    else:
        from reading_copy import render_paper
    if edition.kind == "briefings":
        with TemporaryDirectory() as directory:
            packet = Path(directory) / "briefings.md"
            packet.write_text(briefing_text(source), encoding="utf-8")
            return render_paper(packet)
    data = render_paper(source)
    if source.stem in triad.BOOKS.values():
        triad.pdf_links(source, data)
    return data


def check(root, targets):
    for edition in targets:
        if edition.kind == "briefings":
            page_order(edition.source)
        if not edition.output.is_file():
            raise ValueError(f"missing PDF {edition.output}")
    if (root / "README.md").read_text(encoding="utf-8") != catalogue(root):
        raise ValueError("catalogue out of date, run python3 papers/paper.py build")


def verify(targets):
    changed = []
    for edition in targets:
        if render(edition) != edition.output.read_bytes():
            changed.append(str(edition.output))
        if edition.kind == "briefings":
            expected = len(page_order(edition.source))
            for path in (edition.source.with_suffix(".pdf"), edition.output):
                info = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True,
                                      env=dict(os.environ, LC_ALL="C"))
                pages = re.search(r"^Pages:\s+(\d+)", info.stdout, re.MULTILINE)
                if info.returncode or not pages or int(pages[1]) != expected:
                    raise ValueError(f"expected {expected} printed pages in {path}")
    if changed:
        raise ValueError("fresh printing differs from:\n" + "\n".join(changed))


def build(root, targets):
    # Finish all the typesetting before replacing any published edition.
    catalogue(root)  # Validate the source headings and index markers first.
    outputs = [(edition.output, render(edition)) for edition in targets]
    for path, data in outputs:
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)
        print(path)
    index = root / "README.md"
    text = catalogue(root)
    if index.read_text(encoding="utf-8") != text:
        index.write_text(text, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("new", help="create one manuscript").add_argument("title")
    actions.add_parser("find", help="search the texts offline").add_argument("terms", nargs="*")
    actions.add_parser("build", help="print one or all (begin-again uses its published source) and refresh the index").add_argument(
        "name", nargs="?", help="directory name, paper title or core")
    actions.add_parser("briefings", help="print a paper’s companion separately").add_argument(
        "name", help="directory name, paper title or core")
    actions.add_parser("check", help="check the catalogue, briefing order and PDF presence without TeX")
    actions.add_parser("verify", help="compare fresh prints to PDFs (begin-again uses its published source)").add_argument(
        "name", nargs="?", help="directory name, paper title or core")
    args = parser.parse_args()
    try:
        if args.action == "new":
            source = new(ROOT, args.title)
            print(source)
            print("After editing, run python3 papers/paper.py build", source.stem)
            return
        if args.action == "find":
            results = list(find(ROOT, " ".join(args.terms)))
            for source, title in results:
                print(f"{title}\n  {source}")
            return 0 if results else 1
        sources = manuscripts(ROOT)
        if getattr(args, "name", None) == "core":
            sources = [s for s in sources if s.stem in triad.BOOKS.values()]
        elif getattr(args, "name", None):
            sources = [s for s in sources if s.stem == slug(args.name)]
            if not sources:
                parser.error(f"unknown paper {args.name!r}")
        core = any(s.stem in triad.BOOKS.values() for s in sources)
        goals = triad.synchronize() if core else []
        for source in sources:
            if source.stem == "begin-again":
                published = print_source(source)
                print(f"Draft: {source}\nPublished PDF source: {published}")
                for text in (source, published):
                    goals.extend(printed.begin_again(text.read_text(encoding="utf-8")))
        if args.action in ("build", "verify"):
            if core:
                triad.check_proofs(goals)
            elif goals:
                printed.check(ROOT.parent, goals)
        targets = list(editions(sources))
        if args.action in ("check", "verify"):
            check(ROOT, targets)
            if args.action == "verify":
                verify(targets)
                print(len(targets), "PDFs match a fresh printing")
            else:
                print(len(sources), "manuscripts,", len(targets), "PDFs and a current catalogue")
            return
        if args.action == "briefings":
            targets = [e for e in targets if e.kind == "briefings"]
            if not targets:
                parser.error(f"no briefings for {args.name!r}")
        elif args.name:
            targets = [e for e in targets if e.kind != "briefings"]
        build(ROOT, targets)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
