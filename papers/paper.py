"""Start, typeset or find a Swirl paper. Run with --help for the commands."""

import argparse
import os
from pathlib import Path
import re
from shutil import which
import unicodedata


ROOT = Path(__file__).resolve().parent
START = "<!-- papers -->"
END = "<!-- /papers -->"


def slug(text):
    plain = unicodedata.normalize("NFKD", text.replace("'", "")).encode("ascii", "ignore").decode()
    return re.sub("[^a-z0-9]+", "-", plain.lower()).strip("-")


def manuscripts(root):
    return sorted(p for p in root.glob("*/*.md") if p.stem == p.parent.name)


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
    for source in manuscripts(root):
        text = source.read_text(encoding="utf-8")
        tokens = set(slug(source.stem + " " + text).split("-"))
        if all(word in tokens or word + "s" in tokens for word in words):
            yield source, text.partition("\n")[0].removeprefix("# ")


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


def build(source):
    from reading_copy import render_paper

    data = render_paper(source)
    output = source.with_suffix(".pdf")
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
    actions.add_parser("check", help="check the catalogue and PDF presence without TeX")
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
            print(len(sources), "manuscripts with PDFs and a current catalogue")
            return
        if args.name:
            sources = [s for s in sources if s.stem == slug(args.name)]
            if not sources:
                parser.error(f"unknown paper {args.name!r}")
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
