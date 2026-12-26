"""Populate the reading room's PDF cache, or verify it offline."""

import argparse
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen


ROOM = Path(__file__).resolve().parent
URLS = {
    "one-bit.pdf": "https://raw.githubusercontent.com/Protonk/underhand/"
                   "759f9e7249f5939256ad402184c5162cc69c0523/"
                   "paper/one-bit-is-all-you-need-and-you-aint-got-it.pdf",
    "back-where.pdf": "https://raw.githubusercontent.com/Protonk/widdershins/"
                      "a9358cefa6528a16d57ace0c478036afd3bcfde8/papers/back-where/back-where.pdf",
    "landfall.pdf": "https://raw.githubusercontent.com/Protonk/landfall/"
                    "0ae637a90ae33828bc557e74b4085e2343cd1427/papers/book/LANDFALL.pdf",
    "tilings.pdf": "https://arxiv.org/pdf/0711.3963v1",
    "galaxies.pdf": "https://arxiv.org/pdf/2207.00519v4",
    "hyperbolic.pdf": "https://link.springer.com/content/pdf/10.1007/s00208-026-03349-0.pdf",
    "ballerini.pdf": "https://arxiv.org/pdf/0709.1916v1",
    "bode-flocks.pdf": "https://europepmc.org/api/getPdf?pmcid=PMC3033030",
    "bode-thesis.pdf": "https://etheses.whiterose.ac.uk/id/eprint/1609/1/thesis_Nikolai_final_submission.pdf",
    "condensate.pdf": "https://arxiv.org/pdf/1108.3986v1",
}


def load_source(name, source_dir):
    if source_dir is not None and (source_dir / name).is_file():
        return (source_dir / name).read_bytes()
    if name not in URLS:
        raise FileNotFoundError(f"supply {name} using --from-dir DIRECTORY")
    request = Request(URLS[name])
    if name == "bode-flocks.pdf":
        request.add_header("Accept", "application/pdf")
        request.add_header("User-Agent", "Swirl-Reading-Room/1.0")
    with urlopen(request, timeout=45) as response:
        return response.read()


def verify(name, digest, cache, args):
    dest = cache / name
    if dest.is_file():
        if sha256(dest.read_bytes()).hexdigest() == digest:
            return
        if not args.replace:
            raise ValueError("Cached SHA-256 mismatch. Save this copy or use --replace.")
    elif args.check:
        raise FileNotFoundError("Missing from cache")
    data = load_source(name, args.from_dir)
    if sha256(data).hexdigest() != digest:
        raise ValueError("Source SHA-256 mismatch. Cache unchanged.")
    with TemporaryDirectory(dir=cache) as staging:
        staged = Path(staging) / name
        staged.write_bytes(data)
        staged.replace(dest)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-dir", type=Path, help="prefer PDFs with these names in DIRECTORY")
    parser.add_argument("--available", action="store_true",
                        help="Select the ten editions with URLs, omitting the supplied coda")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--replace", action="store_true",
                      help="Replace mismatched copies only after checking the new digest")
    mode.add_argument("--check", action="store_true", help="verify existing files offline")
    args = parser.parse_args(argv)
    cache = ROOM / "cache"
    if not args.check:
        cache.mkdir(exist_ok=True)
    ok = True
    for line in (ROOM / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split()
        if args.available and name not in URLS:
            continue
        try:
            verify(name, digest, cache, args)
            print(f"OK  {name}")
        except OSError as error:
            ok = False
            print(f"Unavailable  {name}  ({error})")
        except ValueError as error:
            ok = False
            print(f"Mismatch  {name}  ({error})")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
