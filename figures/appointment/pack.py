"""Print three actual deliveries, withholding all the previous calls from the hand."""
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from notes.appointment.witness import parcel

OUTPUT = ROOT / 'site/appointment/index.html'


def standalone():
    page = (HERE / 'index.html.in').read_text(encoding='utf8')
    slips = {key: parcel(key)[1] for key in ('kept', 'passed', 'other')}
    page = page.replace('__DELIVERIES__', json.dumps(slips))
    for path in re.findall(r'<link rel="stylesheet" href="([^"]+)">', page):
        style = (HERE / path).read_text(encoding='utf8')
        page = page.replace(f'<link rel="stylesheet" href="{path}">', f'<style>\n{style}</style>')
    for path in re.findall(r'<script src="([^"]+)"></script>', page):
        source = (HERE / path).read_text(encoding='utf8')
        page = page.replace(f'<script src="{path}"></script>', f'<script>\n{source}</script>')
    return page.replace('<head>', '<head>\n  <!-- Built by figures/appointment/pack.py -->')


if __name__ == '__main__':
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(standalone(), encoding='utf8')
