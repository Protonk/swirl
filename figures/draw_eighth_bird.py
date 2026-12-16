"""Draw both releases looking along +x. Run from any directory with Python 3."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from swirl.dido import FlockSetup
from swirl.flock import coordinates


def diagram():
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 770 300" role="img" '
             'aria-labelledby="title desc">',
             '<title id="title">The closed and open releases</title>',
             '<desc id="desc">Looking along positive x. Positive y runs left and positive z up. '
             'Only R moves, across Dido to the point halfway to Alice.</desc>',
             '<rect width="770" height="300" fill="#fff"/>',
             '<g font-family="system-ui, sans-serif" fill="#172a3a">']
    for panel, layout in enumerate(("closed", "open")):
        lines.append(f'<g transform="translate({386*panel} 0)">')
        lines.append(f'<text x="28" y="30" font-size="21" font-weight="650">{layout.title()}</text>')
        origin_y, origin_z, scale = 228, 145, 21
        lines.append(f'<circle cx="{origin_y}" cy="{origin_z}" r="{4*scale}" fill="none" '
                     'stroke="#bccbd1" stroke-dasharray="3 4"/>')
        lines.append('<path d="M334 145H38l6 -3m-6 3 6 3 M228 242V44l-3 6m3-6 3 6" '
                     'fill="none" stroke="#98aab1"/>')
        lines.append('<g font-size="13" fill="#435b67"><text x="30" y="136">+y</text>'
                     '<text x="238" y="52">+z</text></g>')
        for name, (_, y, z) in coordinates(FlockSetup(layout)).items():
            x, v = origin_y - scale*y, origin_z - scale*z
            lines.append(f'<g transform="translate({x:.5f} {v:.5f})"><title>{name} '
                         f'(y = {y:.3g}, z = {z:.3g})</title>')
            if name == "R":
                lines.append('<path d="M0 -7 7 0 0 7 -7 0Z" fill="#b55420"/>')
            elif name == "Alice":
                lines.append('<path d="M0 -8 8 6 -8 6Z" fill="#007b72"/>')
            else:
                radius = 6 if name == "Dido" else 4.5
                lines.append(f'<circle r="{radius}" fill="#263e53"/>')
            if name in ("R", "Alice", "Dido"):
                lines.append(f'<text y="23" text-anchor="middle" font-size="14" '
                             f'font-weight="600">{name}</text>')
            lines.append('</g>')
        lines.append('<path d="M40 258v6m0-3h84m0-3v6" fill="none" stroke="#435b67"/>')
        lines.append('<text x="82" y="282" font-size="13" text-anchor="middle">4 m</text></g>')
    lines.append('</g></svg>')
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    Path(__file__).with_name("eighth-bird.svg").write_text(diagram(), encoding="utf-8")
