"""Print one playable file with the inspector's actual wiring."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT = ROOT / 'site/occasion/index.html'


def standalone():
    page = (HERE / 'index.html.in').read_text(encoding='utf8')
    wires = (ROOT / 'notes/occasion/press.json').read_text(encoding='utf8')
    page = page.replace('__WIRES__', wires)
    style = (HERE / 'desk.css').read_text(encoding='utf8')
    page = page.replace('<link rel="stylesheet" href="desk.css">', f'<style>\n{style}</style>')
    for path in re.findall(r'<script src="([^"]+)"></script>', page):
        source = (HERE / path).read_text(encoding='utf8')
        page = page.replace(f'<script src="{path}"></script>', f'<script>\n{source}</script>')
    return page.replace('<head>', '<head>\n  <!-- Built by figures/occasion/pack.py -->')


if __name__ == '__main__':
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(standalone(), encoding='utf8')
