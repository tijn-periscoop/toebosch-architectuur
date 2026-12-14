#!/usr/bin/env python3
"""Zet alle afbeeldingen in de repo, zodat de site niet meer van het Framer-CDN afhangt.

- Foto's in content/projects.json die nog naar framerusercontent.com wijzen worden
  gedownload naar assets/img/uploads/projecten/ en het pad wordt aangepast.
- Overige Framer-afbeeldingen die nog in de gegenereerde HTML staan (homepage,
  About, diensten, favicon) worden gedownload naar assets/img/site/. build.py
  gebruikt die lokale versie automatisch zodra die bestaat.
- Foto's die via Pages CMS zijn geüpload en erg groot zijn, worden verkleind
  (max. 2400 px breed), zodat de site snel blijft.
- Van elke afbeelding komen kleinere versies in assets/img/_w512/ en _w1024/
  voor snelle laadtijden op telefoons en in overzichten.

Draait automatisch via .github/workflows/build.yml.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "content" / "projects.json"
IMG_DIR = ROOT / "assets" / "img"
UPLOADS = IMG_DIR / "uploads"
SITE_IMG = IMG_DIR / "site"
WIDTHS = (512, 1024)
EXTS = (".jpg", ".jpeg", ".png", ".webp")
FRAMER = "https://framerusercontent.com/images/"
MAX_W = 2400


def download(name, dest, width=2048):
    if dest.exists():
        return True
    dest.parent.mkdir(parents=True, exist_ok=True)
    try:
        req = urllib.request.Request(f"{FRAMER}{name}?scale-down-to={width}",
                                     headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            dest.write_bytes(r.read())
        print("gedownload:", dest.relative_to(ROOT))
        return True
    except Exception as exc:  # laat de Framer-link staan en ga door
        print("kon niet downloaden:", name, exc, file=sys.stderr)
        return False


def localize(value):
    if not isinstance(value, str) or not value.startswith(FRAMER):
        return value
    name = value[len(FRAMER):].split("?")[0]
    dest = UPLOADS / "projecten" / name
    if not download(name, dest, MAX_W):
        return value
    return "/" + dest.relative_to(ROOT).as_posix()


def localize_projects():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for p in data.get("projects", []):
        if p.get("cover"):
            p["cover"] = localize(p["cover"])
        p["images"] = [localize(i) for i in (p.get("images") or [])]
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def localize_site():
    """Download Framer-afbeeldingen die nog in de gegenereerde HTML staan."""
    names = set()
    for page in list(ROOT.glob("*.html")) + list((ROOT / "projects").glob("*.html")):
        names.update(re.findall(r"framerusercontent\.com/images/([A-Za-z0-9_-]+\.[a-z]+)",
                                page.read_text(encoding="utf-8")))
    for name in sorted(names):
        download(name, SITE_IMG / name)


def make_variants():
    """Kleinere versies van elke afbeelding; verwijdert versies zonder origineel."""
    from PIL import Image, ImageOps
    sources = {}
    for base in (SITE_IMG, UPLOADS):
        for f in base.rglob("*"):
            if f.suffix.lower() in EXTS:
                sources[f.relative_to(IMG_DIR).as_posix()] = f
    for w in WIDTHS:
        vdir = IMG_DIR / f"_w{w}"
        for v in list(vdir.rglob("*")) if vdir.exists() else []:
            if v.is_file() and v.relative_to(vdir).as_posix() not in sources:
                v.unlink()
        for rel, src in sources.items():
            dest = vdir / rel
            if dest.exists() and dest.stat().st_mtime >= src.stat().st_mtime:
                continue
            with Image.open(src) as im:
                if im.width <= w:
                    continue
                im = ImageOps.exif_transpose(im)
                im.thumbnail((w, w * 4))
                dest.parent.mkdir(parents=True, exist_ok=True)
                opts = {"quality": 82, "optimize": True} if src.suffix.lower() in (".jpg", ".jpeg") else {}
                if src.suffix.lower() in (".jpg", ".jpeg") and im.mode != "RGB":
                    im = im.convert("RGB")
                im.save(dest, **opts)


def shrink_uploads():
    try:
        from PIL import Image, ImageOps
    except ImportError:
        print("Pillow niet geïnstalleerd, verkleinen overgeslagen")
        return
    for f in UPLOADS.rglob("*"):
        if f.suffix.lower() not in EXTS:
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
    localize_site()
    shrink_uploads()
    make_variants()
