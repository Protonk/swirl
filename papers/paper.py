"""Start, typeset or find Swirl papers and their companion briefings."""

import argparse
import os
from pathlib import Path
import re
from shutil import which
from tempfile import TemporaryDirectory
import unicodedata


ROOT = Path(__file__).resolve().parent
START = "<!-- papers -->"
END = "<!-- /papers -->"


def slug(text):
    plain = unicodedata.normalize("NFKD", text.replace("'", "")).encode("ascii", "ignore").decode()
    return re.sub("[^a-z0-9]+", "-", plain.lower()).strip("-")


def manuscripts(root):
    return sorted(p for p in root.glob("*/*.md") if p.stem == p.parent.name)


def briefings(source):
    folder = source.parent / "briefings"
    return sorted(p for p in folder.glob("*.md") if p.name != "README.md")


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


def print_briefings(source):
    sheets = page_order(source)
    # Keep every sheet on equal terms, without a separate title page.
    parts = []
    for path in sheets:
        text = path.read_text(encoding="utf-8").strip()
        if not text.startswith("# "):
            raise ValueError(f"missing briefing title in {path}")
        parts.append("#" + text)
    with TemporaryDirectory() as directory:
        packet = Path(directory) / "briefings.md"
        packet.write_text("\n\n<!-- page break -->\n\n".join(parts), encoding="utf-8")
        output = source.parent / "briefings" / "briefings.pdf"
        return build(packet, output)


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
    papers = manuscripts(root)
    for source in papers + [sheet for p in papers for sheet in briefings(p)]:
        text = source.read_text(encoding="utf-8")
        tokens = set(slug(source.stem + " " + text).split("-"))
        if all(word in tokens or word + "s" in tokens for word in words):
            title = text.partition("\n")[0].removeprefix("# ")
            if source.parent.name == "briefings":
                title += " (briefing)"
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
        if not title or not lines[0].startswith("# ") or not question:
            raise ValueError(f"{source.name} needs a title and an opening question")
        path = source.relative_to(root)
        pdf = path.with_suffix(".pdf")
        link = f"[PDF]({pdf})" if (root / pdf).is_file() else "Draft"
        if briefings(source):
            link += f" · [Briefings]({path.parent}/briefings/README.md)"
        title = title.replace("|", r"\|")
        question = question.replace("|", r"\|")
        rows.append(f"| [{title}]({path}) | {link} | {question} |")
    return "\n".join((prefix + START, *rows, END + suffix))


def print_tools():
    """Prefer PATH. Also recognize MacTeX and local TinyTeX installations."""
    if not which("xelatex"):
        folders = [Path("/Library/TeX/texbin")]
        for base in (Path.home() / "Library", ROOT.parent / ".tools",
                     ROOT.parents[1] / "Martingale/.tools"):
            folders.extend(base.glob("TinyTeX/bin/*"))
        for folder in folders:
            if (folder / "xelatex").is_file():
                os.environ["PATH"] += os.pathsep + str(folder)
                break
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


def build(source, output=None):
    from reading_copy import render_paper

    data = render_paper(source)
    output = output or source.with_suffix(".pdf")
    if not output.exists() or output.read_bytes() != data:
        output.write_bytes(data)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("new", help="create one manuscript").add_argument("title")
    actions.add_parser("find", help="search the texts offline").add_argument("terms", nargs="*")
    actions.add_parser("build", help="build one or all and refresh the index").add_argument(
        "name", nargs="?", help="directory name or paper title")
    actions.add_parser("briefings", help="print a paper’s companion separately").add_argument(
        "name", help="directory name or paper title")
    actions.add_parser("check", help="check the catalogue, briefing order and PDF presence without TeX")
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
        index = ROOT / "README.md"
        if args.action == "check":
            if index.read_text(encoding="utf-8") != catalogue(ROOT):
                parser.error("catalogue out of date, run python3 papers/paper.py build")
            for source in sources:
                if not source.with_suffix(".pdf").is_file():
                    parser.error(f"missing PDF for {source.name}")
                if briefings(source):
                    page_order(source)
                    if not (source.parent / "briefings" / "briefings.pdf").is_file():
                        parser.error(f"missing companion PDF for {source.name}")
            print(len(sources), "manuscripts with PDFs and a current catalogue")
            return
        if args.name:
            sources = [s for s in sources if s.stem == slug(args.name)]
            if not sources:
                parser.error(f"unknown paper {args.name!r}")
        if args.action == "briefings":
            if not briefings(sources[0]):
                parser.error(f"no briefings for {args.name!r}")
            print_tools()
            print(print_briefings(sources[0]))
            return
        # The illustrated edition has its own TeX master and drawing program.
        sources = [s for s in sources if not s.with_suffix(".tex").exists()]
        if not sources:
            parser.error("see papers/README.md for the illustrated edition's build")
        print_tools()
        for source in sources:
            print(build(source), flush=True)
        index.write_text(catalogue(ROOT), encoding="utf-8")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
