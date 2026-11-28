"""Resize images and embed them into the HTML template as base64 data URIs.

Usage: python3 -I embed_images.py TEMPLATE.html OUT.html KEY=IMAGE[:WIDTH] ...
Example: embed_images.py template.html out.html __HERO__=hero.jpg:1000 __C1__=cover1.jpg:460

Artifact pages block external images, so every image has to travel inside the file.
Requires ImageMagick (`convert`). Keeps total page size well under the 16MB limit.
"""
import base64, subprocess, sys, tempfile, os

tpl, out, *pairs = sys.argv[1:]
html = open(tpl).read()
for p in pairs:
    key, spec = p.split("=", 1)
    path, _, width = spec.partition(":")
    width = width or "460"
    tmp = tempfile.mktemp(suffix=".jpg")
    subprocess.run(["convert", path, "-resize", f"{width}x", "-quality", "78", "-strip", tmp], check=True)
    data = base64.b64encode(open(tmp, "rb").read()).decode()
    os.remove(tmp)
    html = html.replace(key, "data:image/jpeg;base64," + data)
open(out, "w").write(html)
print(f"wrote {out} ({len(html)//1024} KB)")
