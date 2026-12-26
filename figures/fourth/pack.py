"""One offline game. Print the same reader as the one in the proof."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from swirl.portable import inline

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT = ROOT / 'site/fourth/index.html'


def standalone():
    source = HERE / "index.html.in"
    page = source.read_text(encoding="utf8")
    rules = (ROOT / 'notes/fourth/receipts.json').read_text(encoding='utf8')
    page = page.replace('__RECEIPTS__', rules)
    page = inline(source, page)
    return page.replace('<head>', '<head>\n  <!-- Built by figures/fourth/pack.py -->')


if __name__ == '__main__':
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(standalone(), encoding='utf8')
