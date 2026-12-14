#!/usr/bin/env python3
"""Zet projectfoto's in de repo, zodat de site niet meer van het Framer-CDN afhangt.

- Foto's in content/projects.json die nog naar framerusercontent.com wijzen worden
  gedownload naar assets/img/uploads/projecten/ en het pad wordt aangepast.
- Foto's die via Pages CMS zijn geüpload en erg groot zijn, worden verkleind
  (max. 2400 px breed), zodat de site snel blijft.

Draait automatisch via .github/workflows/build.yml.
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "content" / "projects.json"
UPLOADS = ROOT / "assets" / "img" / "uploads"
FRAMER = "https://framerusercontent.com/images/"
MAX_W = 2400


def localize(value):
    if not isinstance(value, str) or not value.startswith(FRAMER):
        return value
    name = value[len(FRAMER):].split("?")[0]
    dest = UPLOADS / "projecten" / name
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            req = urllib.request.Request(f"{FRAMER}{name}?scale-down-to={MAX_W}",
                                         headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                dest.write_bytes(r.read())
            print("gedownload:", name)
        except Exception as exc:  # laat de Framer-link staan en ga door
            print("kon niet downloaden:", name, exc, file=sys.stderr)
            return value
    return "/" + dest.relative_to(ROOT).as_posix()


def localize_projects():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for p in data.get("projects", []):
        if p.get("cover"):
            p["cover"] = localize(p["cover"])
        p["images"] = [localize(i) for i in (p.get("images") or [])]
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def shrink_uploads():
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print("Pillow niet geïnstalleerd, verkleinen overgeslagen")
        return
    for f in UPLOADS.rglob("*"):
        if f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        with Image.open(f) as im:
            if im.width <= MAX_W:
                continue
            im = ImageOps.exif_transpose(im)
            im.thumbnail((MAX_W, MAX_W * 4))
            opts = {"quality": 85, "optimize": True} if f.suffix.lower() in (".jpg", ".jpeg") else {}
            im.save(f, **opts)
            print("verkleind:", f.relative_to(ROOT))


if __name__ == "__main__":
    localize_projects()
    shrink_uploads()
