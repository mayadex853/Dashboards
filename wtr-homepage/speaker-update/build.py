"""Build the /speaker-update page (Manny Wolfe redesign of /speaker).

Outputs:
  speaker-update.js   loader for the Kajabi Code block: <div id="spu-mount"></div><script src=".../speaker-update.js"></script>
  preview.html        standalone review page with a stand-in booking form

Usage: python3 build.py [IMG_BASE]
  IMG_BASE defaults to the jsDelivr URL of this folder's img/ at the commit in IMG_SHA.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from build import KAJABI, PREVIEW_FORM, minify_css  # noqa: E402

HERE = Path(__file__).parent
IMG_SHA = (HERE / "IMG_SHA").read_text().strip() if (HERE / "IMG_SHA").exists() else ""
IMG = sys.argv[1] if len(sys.argv) > 1 else f"https://cdn.jsdelivr.net/gh/mayadex853/Dashboards@{IMG_SHA}/wtr-homepage/speaker-update/img/"


def html(img):
    return (HERE / "page.html").read_text().replace("{{K}}", KAJABI).replace("{{IMG}}", img)


def main():
    css = minify_css((HERE / "page.css").read_text())
    js = (HERE / "page.js").read_text()
    body = html(IMG)
    loader = ("(function(){"
              f"var st=document.createElement('style');st.textContent={json.dumps(css)};document.head.appendChild(st);"
              f"var H={json.dumps(body)};var m=document.getElementById('spu-mount');if(m)m.innerHTML=H;\n{js}\n"
              "function go(){spuInit(document.getElementById('spu'));}"
              "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();"
              "})();\n")
    (HERE / "speaker-update.js").write_text(loader)
    prev = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Speaker update (preview)</title><style>{css}</style><style>html,body{{margin:0;background:#0a0908}}.modal{{display:none}}</style></head><body>
{html('img/')}
<div class="modal two-step" id="two-step"><div class="modal__content">{PREVIEW_FORM}</div></div>
<script>{js}
spuInit(document.getElementById('spu'));
document.addEventListener('submit',function(e){{e.preventDefault();alert('Preview only.');}});
</script></body></html>"""
    (HERE / "preview.html").write_text(prev)
    print("built", len(loader), "bytes; img base", IMG)


if __name__ == "__main__":
    main()
