#!/usr/bin/env python3
"""Run from repository root on art/refs. Downloads official CC0 packages."""
import io, pathlib, urllib.request, zipfile
packs = {
  "sci-fi-sounds": "https://kenney.nl/media/pages/assets/sci-fi-sounds/6b296f9ecf-1677589334/kenney_sci-fi-sounds.zip",
  "impact-sounds": "https://kenney.nl/media/pages/assets/impact-sounds/87b4ddecda-1677589768/kenney_impact-sounds.zip",
  "rpg-audio": "https://kenney.nl/media/pages/assets/rpg-audio/8e99002d76-1677590336/kenney_rpg-audio.zip",
  "digital-audio": "https://kenney.nl/media/pages/assets/digital-audio/216eac4753-1677590265/kenney_digital-audio.zip"
}
root = pathlib.Path("art/sfx/kenney")
for name, url in packs.items():
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=120) as response:
        data = response.read()
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        entries = [(i, pathlib.PurePosixPath(i.filename)) for i in z.infolist() if not i.is_dir()]
        chosen = [(i,p) for i,p in entries if p.suffix.lower() in (".ogg",".wav") or "license" in p.name.lower()]
        audio = [p for i,p in chosen if p.suffix.lower() in (".ogg",".wav")]
        licenses = [p for i,p in chosen if "license" in p.name.lower()]
        if not audio or not licenses:
            raise RuntimeError(f"{name}: missing audio or original license")
        for i,p in chosen:
            if p.is_absolute() or ".." in p.parts:
                raise ValueError(p)
            target = root / name / p
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(i))
        print(name, len(audio), "audio files", len(licenses), "license files")
