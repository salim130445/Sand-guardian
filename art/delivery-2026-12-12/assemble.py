from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from shutil import copyfileobj

root = Path(__file__).resolve().parent
specs = [["Sand_Guardian_VFX_50.zip",24,36552374,"cbe9da520c456e843159bddc7b4aacba1ec4a9c89da0da343baa0457b8017e2a"],["Sand_Guardian_Other_Art_2026-12-12.zip",48,75340283,"8784bb77a30d3f89eb00a08d00b28d0e62a39b511f13e76e4a872381739f1dd4"]]
for name, count, size, digest in specs:
    out = root / name
    tmp = root / (name + ".tmp")
    try:
        with tmp.open("wb") as dest:
            for i in range(count):
                with (root / f"{name}.part{i:03d}").open("rb") as src:
                    copyfileobj(src, dest)
        with tmp.open("rb") as src:
            assert sha256(src.read()).hexdigest() == digest, name + ": SHA256 mismatch"
        assert tmp.stat().st_size == size, name + ": size mismatch"
        with ZipFile(tmp) as z:
            assert z.testzip() is None, name + ": CRC mismatch"
        tmp.replace(out)
        print("Verified:", out)
    finally:
        if tmp.exists():
            tmp.unlink()
