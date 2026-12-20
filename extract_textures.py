#!/usr/bin/env python3
"""Extract official Minecraft Java Edition textures into ./assets/textures/ for LOCAL personal viewing.

Priority order:
  1. --jar <path-to-minecraft.jar>
  2. Local Minecraft launcher install (%APPDATA%/.minecraft/versions/*/*.jar, preferring 26.4.1/26.4)
  3. --from-mcmeta fallback (downloads misode/mcmeta 26.4.1-assets archive for personal local use)

Note: Mojang's textures are copyrighted. Keep ./assets/textures/ local/personal and do not redistribute publicly.
"""
import argparse
import os
import pathlib
import sys
import urllib.request
import zipfile

BASE = pathlib.Path(__file__).resolve().parent
OUT_DIR = BASE / 'assets' / 'textures'
TARGET_PREFIXES = (
    'assets/minecraft/textures/item/',
    'assets/minecraft/textures/block/',
    'assets/minecraft/textures/mob_effect/',
)
MCMETA_ZIP_URL = 'https://codeload.github.com/misode/mcmeta/zip/refs/heads/26.4.1-assets'


def find_local_jar() -> pathlib.Path | None:
    appdata = os.environ.get('APPDATA')
    candidates: list[pathlib.Path] = []
    if appdata:
        versions_dir = pathlib.Path(appdata) / '.minecraft' / 'versions'
        if versions_dir.exists():
            try:
                for vdir in versions_dir.iterdir():
                    if vdir.is_dir():
                        jar = vdir / f'{vdir.name}.jar'
                        if jar.exists():
                            candidates.append(jar)
            except PermissionError:
                return None
    if not candidates:
        return None
    # Prefer 26.4.1, then 26.4, else newest modified
    for preferred in ('26.4.1', '26.4'):
        for c in candidates:
            if c.parent.name == preferred:
                return c
    return max(candidates, key=lambda p: p.stat().st_mtime)


def extract_from_zip(zip_path: pathlib.Path, strip_root: str = '') -> dict[str, int]:
    counts = {'item': 0, 'block': 0, 'mob_effect': 0}
    with zipfile.ZipFile(zip_path, 'r') as zf:
        for info in zf.infolist():
            if info.is_dir() or not info.filename.endswith('.png'):
                continue
            rel = info.filename[len(strip_root):] if strip_root and info.filename.startswith(strip_root) else info.filename
            for prefix in TARGET_PREFIXES:
                if rel.startswith(prefix):
                    sub = rel[len('assets/minecraft/textures/'):]
                    dest = OUT_DIR / sub
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(zf.read(info.filename))
                    bucket = sub.split('/', 1)[0]
                    counts[bucket] = counts.get(bucket, 0) + 1
                    break
    return counts


def write_notice(source_desc: str, counts: dict[str, int]) -> None:
    notice = BASE / 'assets' / 'README.txt'
    notice.parent.mkdir(parents=True, exist_ok=True)
    notice.write_text(
        f"Local Minecraft Textures (extracted for personal offline viewing)\n"
        f"Source: {source_desc}\n"
        f"Counts: item={counts['item']}, block={counts['block']}, mob_effect={counts['mob_effect']}\n\n"
        f"NOTICE: These PNG textures are copyrighted assets owned by Mojang Studios / Microsoft.\n"
        f"Keep this folder for personal local use only; do not redistribute or commit publicly.\n",
        encoding='utf-8',
    )


def main() -> int:
    parser = argparse.ArgumentParser(description='Extract original Minecraft textures into ./assets/textures/')
    parser.add_argument('--jar', type=pathlib.Path, help='Path to a Minecraft Java client .jar')
    parser.add_argument('--from-mcmeta', action='store_true', help='Download 26.4.1-assets from misode/mcmeta')
    args = parser.parse_args()

    if args.jar:
        if not args.jar.exists():
            print(f"ERROR: JAR not found: {args.jar}")
            return 1
        print(f"Extracting textures from: {args.jar}")
        counts = extract_from_zip(args.jar)
        write_notice(str(args.jar), counts)
        print(f"Done! {counts}")
        return 0

    if not args.from_mcmeta:
        local_jar = find_local_jar()
        if local_jar:
            print(f"Found local Minecraft JAR: {local_jar}")
            counts = extract_from_zip(local_jar)
            write_notice(str(local_jar), counts)
            print(f"Done! {counts}")
            return 0
        print("No local Minecraft .jar found in %APPDATA%/.minecraft/versions/.")
        print("Re-run with --jar <path> or --from-mcmeta to pull 26.4.1 textures from misode/mcmeta.")
        return 2

    tmp_zip = BASE / 'assets' / '_tmp_mcmeta_assets.zip'
    tmp_zip.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {MCMETA_ZIP_URL} ...")
    urllib.request.urlretrieve(MCMETA_ZIP_URL, tmp_zip)
    try:
        with zipfile.ZipFile(tmp_zip, 'r') as zf:
            first_name = zf.namelist()[0]
            strip_root = first_name.split('/', 1)[0] + '/' if '/' in first_name else ''
        counts = extract_from_zip(tmp_zip, strip_root=strip_root)
        write_notice('misode/mcmeta (26.4.1-assets)', counts)
        print(f"Done! Extracted to {OUT_DIR}: {counts}")
    finally:
        if tmp_zip.exists():
            tmp_zip.unlink()
    return 0


if __name__ == '__main__':
    sys.exit(main())
