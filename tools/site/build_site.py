"""Build the GitHub Pages site from static/ and sections of the README.

    python3 tools/site/build_site.py <output dir>

Copies static/ into the output folder. In static/index.md every line
`<!-- readme:NAME -->` is replaced with the README text between
`<!-- site:NAME -->` and `<!-- /site:NAME -->`, so the page and the README share
one text. Links to files in the repository are pointed at GitHub; images and
videos under docs/media and docs/images are copied next to the page instead.
The publish workflow runs this before deploying to the gh-pages branch.
"""

import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = os.environ.get("GITHUB_REPOSITORY", "Malte-D/esphome-tilt-window-opener")
BRANCH = "main"
ASSET_DIRS = ("docs/media/", "docs/images/")

SECTION = re.compile(r"<!-- site:([\w-]+) -->\n(.*?)\n<!-- /site:\1 -->", re.S)
INCLUDE = re.compile(r"^<!-- readme:([\w-]+) -->$", re.M)
LINK = re.compile(r'(\]\(|\b(?:src|href)=")([^)"\s]+)')
ASSET = re.compile(r"\bdocs/(?:media|images)/[\w.-]+")


def github_url(url):
    """Repository-relative link -> link on GitHub; anything else is returned unchanged."""
    if re.match(r"[a-z][a-z0-9+.-]*:|#|/", url, re.I):
        return url
    path, _, anchor = url.partition("#")
    target = (ROOT / path).resolve()
    if not path or not target.exists() or not target.is_relative_to(ROOT):
        return url  # a file of the site itself, e.g. ./manifest.json
    rel = target.relative_to(ROOT).as_posix()
    if target.is_file() and rel.startswith(ASSET_DIRS):
        return url  # copied next to the page
    if rel == "README.md":
        new = f"https://github.com/{REPO}"
    else:
        new = f"https://github.com/{REPO}/{'tree' if target.is_dir() else 'blob'}/{BRANCH}/{rel}"
    return new + (f"#{anchor}" if anchor else "")


def main(out):
    out = Path(out)
    shutil.copytree(ROOT / "static", out, dirs_exist_ok=True)

    sections = {m.group(1): m.group(2).strip("\n") for m in SECTION.finditer((ROOT / "README.md").read_text())}

    def include(m):
        if m.group(1) not in sections:
            sys.exit(f"README.md has no section <!-- site:{m.group(1)} -->")
        # raw: the README is not a Liquid template
        return "{% raw %}\n" + sections[m.group(1)] + "\n{% endraw %}"

    page = INCLUDE.sub(include, (ROOT / "static" / "index.md").read_text())
    page = LINK.sub(lambda m: m.group(1) + github_url(m.group(2)), page)
    (out / "index.md").write_text(page)

    for rel in sorted(set(ASSET.findall(page))):
        src = ROOT / rel
        if not src.is_file():
            sys.exit(f"missing asset {rel}")
        (out / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, out / rel)
        print("asset", rel)
    print("wrote", out / "index.md")


if __name__ == "__main__":
    main(sys.argv[1])
