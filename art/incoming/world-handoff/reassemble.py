"""Restore original source PNGs, without recompression. Run from any directory."""
from pathlib import Path
import struct, zlib
root = Path(__file__).resolve().parent
sizes = {
  "monsters-01.png": 1098437,
  "monsters-02.png": 1128028,
  "monsters-03.png": 1127464,
  "monsters-04.png": 876054,
  "nature-01.png": 1986567,
  "nature-02.png": 2134238,
  "nature-03.png": 1956305,
  "nature-04.png": 2491992,
  "nature-05.png": 2814356,
  "nature-06.png": 2459498,
  "nature-07.png": 3282625,
  "nature-08.png": 2946962,
  "nature-09.png": 1997059,
  "nature-10.png": 2117123,
  "indoor-city-main.png": 2988172,
  "indoor-city-floorplan.png": 2800938,
  "indoor-city-details.png": 3253817,
  "open-world-clean.png": 3799595,
  "open-world-monsters.png": 3422982
}
out = root / "png"
out.mkdir(exist_ok=True)
def check_png(data):
    assert data[:8] == b'\x89PNG\r\n\x1a\n', "Invalid PNG signature"
    pos = 8
    while pos < len(data):
        n = struct.unpack_from(">I", data, pos)[0]
        typ = data[pos+4:pos+8]
        end = pos+8+n
        assert end+4 <= len(data), "Truncated chunk"
        assert zlib.crc32(data[pos+4:end]) & 0xffffffff == struct.unpack_from(">I", data, end)[0], "Invalid PNG CRC"
        pos = end+4
        if typ == b"IEND":
            assert pos == len(data), "Unexpected data after IEND"
            return
    raise ValueError("Missing IEND")
for name, size in sizes.items():
    direct = root / name
    if direct.exists():
        data = direct.read_bytes()
    else:
        parts = sorted((root/"parts").glob(name+".part*"))
        assert len(parts) == (size+749999)//750000, f"Missing parts: {name}"
        for i, p in enumerate(parts):
            assert p.name == f"{name}.part{i:02d}"
            assert p.stat().st_size == min(750000, size-i*750000)
        data = b"".join(p.read_bytes() for p in parts)
    assert len(data) == size, f"Size mismatch: {name}"
    check_png(data)
    (out/name).write_bytes(data)
    print(f"OK {name}: {size} bytes")
print("All 19 PNGs restored and checked.")
