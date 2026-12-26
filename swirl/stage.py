"""Prepare the directory served under /swirl/ without changing the checkout."""

import argparse
from pathlib import Path
import re
import shutil
import sys

from .editions import ROOT

REPO = "https://github.com/Protonk/swirl/blob/main/"
EXTRAS = {
    "after-you/index.html": "figures/after-you/index.html",
    "sky/index.html": "figures/ant-sky/offline/one-ant.html",
    "sky/horizon.jpg": "figures/ant-sky/horizon.jpg",
}


def stage(destination):
    if ROOT / "site" in destination.resolve().parents:
        raise ValueError("Choose a destination outside site/")
    shutil.copytree(ROOT / "site", destination)
    for address, source in EXTRAS.items():
        target = destination / address
        target.parent.mkdir(exist_ok=True)
        if address == "after-you/index.html":
            text = (ROOT / source).read_text(encoding="utf-8")
            text = re.sub(r"""(href=["'])\.\./\.\./""", r"\1" + REPO, text)
            target.write_text(text, encoding="utf-8")
        else:
            shutil.copyfile(ROOT / source, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new directory for the Pages upload")
    destination = parser.parse_args().directory
    try:
        stage(destination)
    except (ValueError, OSError) as error:
        sys.exit(f"Could not stage {destination}: {error}")
    print(f"Staged Swirl in {destination}")


if __name__ == "__main__":
    main()
