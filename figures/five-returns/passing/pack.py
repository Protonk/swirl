"""Keep the local entry point usable with access to just one file."""
from base64 import b64encode
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "index.html"


def standalone():
    page = (HERE / "index.html.in").read_text(encoding="utf8")
    icon = "../../../site/mark.svg"
    data = b64encode((HERE / icon).read_bytes()).decode("ascii")
    page = page.replace(icon, "data:image/svg+xml;base64," + data)

    # Scripts sit after the markup so inline execution sees the template.
    def inline(match):
        source = (HERE / match[1]).read_text(encoding="utf8")
        return f"<script>\n{source}</script>"

    page = re.sub(r'<script src="([^"]+)"></script>', inline, page)
    return page.replace("<head>", "<head>\n<!-- Generated from index.html.in by pack.py -->")


if __name__ == "__main__":
    OUTPUT.write_text(standalone(), encoding="utf8")
