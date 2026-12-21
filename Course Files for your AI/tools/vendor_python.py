"""Bundle Pyodide (Python compiled for the browser) so the dashboard runs Python offline.

Chrome blocks fetch() and ES modules on file:// pages, so the Pyodide files are
rewritten as classic scripts the dashboard can load with <script> tags:

    app/python/pyodide.js          the loader (unchanged)
    app/python/pyodide-asm.js      pyodide.asm.mjs as a classic script
    app/python/pyodide-wasm.js     pyodide.asm.wasm as base64
    app/python/python-stdlib.js    python_stdlib.zip as base64
    app/python/pyodide-lock.js     pyodide-lock.json

Usage (needs internet once, to download the npm package):

    python3 -B tools/vendor_python.py            # version below
    python3 -B tools/vendor_python.py path/to/unpacked/npm/package
"""
import base64
import io
import json
import sys
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "app" / "python"
VERSION = "314.0.8"
HEADER = "/* Pyodide %s (MPL-2.0, https://pyodide.org). Bundled by tools/vendor_python.py. */\n"


def read_package(source):
    names = ["pyodide.js", "pyodide.asm.mjs", "pyodide.asm.wasm", "python_stdlib.zip",
             "pyodide-lock.json", "package.json"]
    if source:
        folder = Path(source)
        return {name: (folder / name).read_bytes() for name in names}
    url = "https://registry.npmjs.org/pyodide/-/pyodide-%s.tgz" % VERSION
    data = urllib.request.urlopen(url).read()
    files = {}
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        for name in names:
            files[name] = tar.extractfile("package/" + name).read()
    return files


def main():
    files = read_package(sys.argv[1] if len(sys.argv) > 1 else None)
    version = json.loads(files["package.json"])["version"]
    head = HEADER % version
    asm = files["pyodide.asm.mjs"].decode("utf-8")
    if "export default _createPyodideModule" not in asm:
        raise SystemExit("pyodide.asm.mjs changed shape; update tools/vendor_python.py")
    asm = asm.replace("import.meta.url", "__PU_ASM_URL")
    asm = asm.replace("export default _createPyodideModule",
                      "globalThis._createPyodideModule=_createPyodideModule")
    OUT.mkdir(parents=True, exist_ok=True)
    out = {
        "pyodide.js": head + files["pyodide.js"].decode("utf-8"),
        "pyodide-asm.js": head + "var __PU_ASM_URL=document.currentScript?document.currentScript.src:location.href;\n" + asm,
        "pyodide-wasm.js": head + 'window.PU_PY_WASM="%s";\n' % base64.b64encode(files["pyodide.asm.wasm"]).decode(),
        "python-stdlib.js": head + 'window.PU_PY_STDLIB="%s";\n' % base64.b64encode(files["python_stdlib.zip"]).decode(),
        "pyodide-lock.js": head + "window.PU_PY_LOCK=" + files["pyodide-lock.json"].decode("utf-8") + ";\n",
    }
    for name, text in out.items():
        (OUT / name).write_text(text, encoding="utf-8")
    (OUT / "VERSION").write_text(version + "\n", encoding="utf-8")
    print("Pyodide", version, "->", OUT)


if __name__ == "__main__":
    main()
