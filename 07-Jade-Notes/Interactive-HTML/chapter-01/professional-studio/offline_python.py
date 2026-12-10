"""Pin and embed the Pyodide standard-library runtime for local file use."""
import base64
import gzip
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen

VERSION = "0.27.7"
CDN = f"https://cdn.jsdelivr.net/pyodide/v{VERSION}/full/"
SOURCES = {
    "pyodide.js": "b4cb23a53aba19c221659b9fb40a2f18281d685691dc06647fb0afd0681baf98",
    "pyodide.asm.js": "6b4c90de5b7172873f04f21884d0e9d2274e305fe32116558fe3e4fbe3618d51",
    "pyodide.asm.wasm": "a50dd1843f805a0b7c45b61037ee0d7b26dfe85efe0e18ef95a34ad24e401f5f",
    "python_stdlib.zip": "16611534726e5d8ac2bd8f926410b2dcb8d6f49aa24913463533b457a2115c16",
    "pyodide-lock.json": "9c45b916001a750f4102fc287494f3eab215909c7535c626a20db80fd6333e2c",
    "LICENSE": "1f256ecad192880510e84ad60474eab7589218784b9a50bc7ceee34c2b91f1d5",
}


def runtime_payload(cache: Path):
    cache.mkdir(parents=True, exist_ok=True)
    data = {}
    for name, expected in SOURCES.items():
        path = cache / name
        raw = path.read_bytes() if path.exists() else None
        if raw is None:
            url = CDN + name
            if name == "LICENSE":
                url = f"https://raw.githubusercontent.com/pyodide/pyodide/{VERSION}/LICENSE"
            with urlopen(url, timeout=60) as response:
                raw = response.read()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"Pyodide {VERSION} checksum mismatch for {name}")
        if not path.exists():
            path.write_bytes(raw)
        data[name] = base64.b64encode(gzip.compress(raw, mtime=0)).decode("ascii")
    return "window.CHAPTER01_PYODIDE=" + json.dumps(data, separators=(",", ":")) + ";\n"
