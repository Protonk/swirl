"""One offline game. Print the same reader as the one in the proof."""
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUTPUT = ROOT / 'site/fourth/index.html'


def standalone():
    page = (HERE / 'index.html.in').read_text(encoding='utf8')
    rules = (ROOT / 'notes/fourth/receipts.json').read_text(encoding='utf8')
    page = page.replace('__RECEIPTS__', rules)
    for path in re.findall(r'<link rel="stylesheet" href="([^"]+)">', page):
        style = (HERE / path).read_text(encoding='utf8')
        page = page.replace(f'<link rel="stylesheet" href="{path}">', f'<style>\n{style}</style>')
    for path in re.findall(r'<script src="([^"]+)"></script>', page):
        source = (HERE / path).read_text(encoding='utf8')
        page = page.replace(f'<script src="{path}"></script>', f'<script>\n{source}</script>')
    return page.replace('<head>', '<head>\n  <!-- Built by figures/fourth/pack.py -->')


if __name__ == '__main__':
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(standalone(), encoding='utf8')
