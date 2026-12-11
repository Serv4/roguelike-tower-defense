"""Render the template C icon set (templates/ui-vorlagen.html) to PNGs for Roblox.

Reads the <symbol> defs, the .f1/.f2/.dk/.ln/.lw styles and the IC colour map straight
from the template, so the PNGs match the mockup 1:1 (2.3 px black outline at 24 px).
Renders with headless Chrome (transparent background) and crops one PNG per icon.

    py tools/render_icons.py [--size 256] [--chrome PATH]

Output: assets/icons/c/<name>.png (size x size, icon at 86 % so the outline is not cut).
Uploading to Roblox is a separate, manual step: every upload creates an asset.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "ui-vorlagen.html"
OUT = ROOT / "assets" / "icons" / "c"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, default=256)
    ap.add_argument("--chrome", default=CHROME)
    args = ap.parse_args()
    size = args.size

    src = TEMPLATE.read_text(encoding="utf-8")
    defs = re.search(r"<defs>.*?</defs>", src, re.S).group(0)
    names = re.findall(r'<symbol id="i-([a-z]+)"', defs)
    styles = "\n".join(re.findall(r"^\.(?:f1|f2|dk|ln|lw)\{[^}]*\}", src, re.M))
    ic_src = re.search(r"const IC=(\{.*?\});", src, re.S).group(1)
    colours = {}
    for name, body in re.findall(r"([a-z]+):\[([^\]]*)\]", ic_src):
        colours[name] = re.findall(r"'(#[0-9A-Fa-f]{3,6})'", body)

    cols = 6
    rows = (len(names) + cols - 1) // cols
    inner = round(size * 0.86)
    cells = []
    for i, n in enumerate(names):
        c = colours.get(n, ["#fff"])
        c1, c2 = c[0], (c[1] if len(c) > 1 else c[0])
        x, y = (i % cols) * size, (i // cols) * size
        off = (size - inner) // 2
        cells.append(
            f'<svg style="position:absolute;left:{x + off}px;top:{y + off}px;width:{inner}px;'
            f'height:{inner}px;overflow:visible;--c1:{c1};--c2:{c2}" viewBox="0 0 24 24">'
            f'<use href="#i-{n}"/></svg>'
        )
    html = f"""<!doctype html><html><head><style>
html,body{{margin:0;background:transparent}}
:root{{--ic-line:#000;--ic-w:2.3}}
{styles}
</style></head><body>
<svg width="0" height="0" style="position:absolute">{defs}</svg>
{''.join(cells)}
</body></html>"""

    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "icons.html"
        shot = Path(tmp) / "sheet.png"
        page.write_text(html, encoding="utf-8")
        subprocess.run([
            args.chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--default-background-color=00000000",
            f"--window-size={cols * size},{rows * size}",
            f"--screenshot={shot}", page.as_uri(),
        ], check=True, capture_output=True)
        sheet = Image.open(shot).convert("RGBA")
        for i, n in enumerate(names):
            x, y = (i % cols) * size, (i // cols) * size
            sheet.crop((x, y, x + size, y + size)).save(OUT / f"{n}.png")
    print(f"{len(names)} icons -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
