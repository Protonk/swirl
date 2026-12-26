"""Print three actual deliveries, withholding all the previous calls from the hand."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
from notes.appointment.witness import parcel
from swirl.portable import inline

OUTPUT = ROOT / 'site/appointment/index.html'


def standalone():
    source = HERE / "index.html.in"
    page = source.read_text(encoding="utf8")
    slips = {key: parcel(key)[1] for key in ('kept', 'passed', 'other')}
    page = page.replace('__DELIVERIES__', json.dumps(slips))
    page = inline(source, page)
    return page.replace('<head>', '<head>\n  <!-- Built by figures/appointment/pack.py -->')


if __name__ == '__main__':
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(standalone(), encoding='utf8')
