"""Menyusun dist/index.html: template + JSZip + font piksel, semuanya tertanam (jalan offline)."""
import base64
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
nm = root / "node_modules"

js = (nm / "jszip/dist/jszip.min.js").read_text(encoding="utf8")
font = base64.b64encode(
    (nm / "@fontsource/pixelify-sans/files/pixelify-sans-latin-500-normal.woff").read_bytes()
).decode()

html = (root / "src/index.template.html").read_text(encoding="utf8")
assert "<!--JSZIP-->" in html and "__FONT_B64__" in html, "penanda template tidak ditemukan"
assert "</script" not in js

out = html.replace("<!--JSZIP-->", "<script>" + js + "</script>").replace("__FONT_B64__", font)
(root / "dist").mkdir(exist_ok=True)
(root / "dist/index.html").write_text(out, encoding="utf8")
print("dist/index.html", len(out), "byte")
