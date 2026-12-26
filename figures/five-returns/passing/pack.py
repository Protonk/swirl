"""Keep the local entry point usable with access to just one file."""
from base64 import b64encode
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from swirl.portable import inline

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "index.html"


def standalone():
    source = HERE / "index.html.in"
    page = source.read_text(encoding="utf8")
    icon = "../../../site/mark.svg"
    data = b64encode((HERE / icon).read_bytes()).decode("ascii")
    page = page.replace(icon, "data:image/svg+xml;base64," + data)
    page = inline(source, page)
    return page.replace("<head>", "<head>\n<!-- Generated from index.html.in by pack.py -->")


if __name__ == "__main__":
    OUTPUT.write_text(standalone(), encoding="utf8")
