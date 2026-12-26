"""Print one playable file with the inspector's actual wiring."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.portable import inline

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT = ROOT / 'site/occasion/index.html'


def standalone():
    source = HERE / "index.html.in"
    page = source.read_text(encoding="utf8")
    wires = (ROOT / 'notes/occasion/press.json').read_text(encoding='utf8')
    page = page.replace('__WIRES__', wires)
    page = inline(source, page)
    return page.replace('<head>', '<head>\n  <!-- Built by figures/occasion/pack.py -->')


if __name__ == '__main__':
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(standalone(), encoding='utf8')
