#!/usr/bin/env python3
"""Reassemble original PNGs from repository parts; no network, no game edits."""
import hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent
out = root / "png"
out.mkdir(exist_ok=True)
for manifest in sorted((root / "manifests").glob("*.json")):
    m = json.loads(manifest.read_text())
    buf = bytearray()
    for p in m["parts"]:
        data = (root / p["path"]).read_bytes()
        sha = hashlib.sha1(("blob %d\0" % len(data)).encode() + data).hexdigest()
        if sha != p["sha"]:
            raise ValueError("Invalid part: " + p["path"])
        buf.extend(data)
    if len(buf) != m["size"] or not buf.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Invalid PNG: " + m["name"])
    target = out / m["name"]
    target.write_bytes(buf)
    print(target.name, len(buf), hashlib.sha256(buf).hexdigest())
