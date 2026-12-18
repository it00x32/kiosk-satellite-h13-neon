#!/usr/bin/env python3
"""Validate and build a no-code Kiosk Satellite plugin ZIP."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

MAX_PACKAGE_BYTES = 4 * 1024 * 1024
MAX_PACKAGE_FILES = 512
MAX_MANIFEST_BYTES = 32 * 1024
MAX_JSON_ASSET_BYTES = 64 * 1024


def build_manifest(path: Path, version: str | None = None) -> bytes:
    source = path.read_bytes()
    manifest = json.loads(source)
    chosen = manifest.get("version") if version is None else version
    if (
        not isinstance(chosen, str)
        or len(chosen) > 40
        or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9.-]+)?", chosen)
    ):
        raise ValueError(
            "Plugin version must be major.minor.patch with an optional prerelease suffix."
        )
    if version is None:
        return source
    manifest["version"] = chosen
    return (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def asset_files(plugin: Path):
    assets = plugin / "assets"
    if assets.is_symlink():
        raise ValueError("Asset directories cannot be symbolic links")
    if not assets.exists():
        return []
    if not assets.is_dir():
        raise ValueError("assets must be a directory")
    result = []
    for file in sorted(assets.rglob("*")):
        if file.is_symlink():
            raise ValueError("Assets cannot be symbolic links")
        if not file.is_file():
            continue
        rel = file.relative_to(assets).as_posix()
        if len(rel) > 240 or any(
            part in (".", "..")
            or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}", part)
            for part in rel.split("/")
        ):
            raise ValueError(f"Invalid asset path: {rel}")
        result.append(("assets/" + rel, file))
    if len(result) + 3 > MAX_PACKAGE_FILES:
        raise ValueError("At most 512 package files are supported")
    return result


def add_zip_entry(archive: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    archive.writestr(info, data)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--version",
        help="Package version override, normally supplied by the release tag",
    )
    args = parser.parse_args()

    plugin = Path(__file__).resolve().parents[1]
    manifest_bytes = build_manifest(plugin / "kiosk-satellite-plugin.json", args.version)
    if len(manifest_bytes) > MAX_MANIFEST_BYTES:
        raise SystemExit("Manifest exceeds 32 KB")
    manifest = json.loads(manifest_bytes)
    if "entryClass" in manifest:
        raise SystemExit("This builder supports no-code plugins only.")

    assets = asset_files(plugin)
    asset_map = {name: file for name, file in assets}
    for name, file in assets:
        if name.endswith(".json"):
            data = file.read_bytes()
            if len(data) > MAX_JSON_ASSET_BYTES:
                raise SystemExit(f"{name} exceeds 64 KB")
            json.loads(data)

    for skin in manifest.get("dashboard", {}).get("skins", []):
        skin_key = "assets/" + skin["skin"]
        if skin_key not in asset_map:
            raise SystemExit(f"Missing skin file: {skin_key}")
        skin_obj = json.loads(asset_map[skin_key].read_bytes())
        for card_type, card_path in skin_obj.get("cards", {}).items():
            card_key = "assets/" + card_path
            if card_key not in asset_map:
                raise SystemExit(
                    f"Missing card template {card_key} referenced by {skin['key']}.{card_type}"
                )

    for card in manifest.get("dashboard", {}).get("cards", []):
        card_key = "assets/" + card["template"]
        if card_key not in asset_map:
            raise SystemExit(f"Missing card template: {card_key}")

    license_bytes = (plugin / "LICENSE").read_bytes()
    out = plugin / "dist"
    out.mkdir(exist_ok=True)
    package = out / f"{manifest['id']}-{manifest['version']}.zip"

    expanded = (
        len(manifest_bytes)
        + len(license_bytes)
        + sum(file.stat().st_size for _, file in assets)
    )
    if expanded > MAX_PACKAGE_BYTES:
        raise SystemExit("Expanded plugin exceeds 4 MB")

    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED) as archive:
        add_zip_entry(archive, "kiosk-satellite-plugin.json", manifest_bytes)
        add_zip_entry(archive, "LICENSE", license_bytes)
        for name, file in assets:
            add_zip_entry(archive, name, file.read_bytes())

    if package.stat().st_size > MAX_PACKAGE_BYTES:
        raise SystemExit("Plugin ZIP exceeds 4 MB")

    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    package.with_suffix(".zip.sha256").write_text(f"{digest}  {package.name}\n")
    (out / "kiosk-satellite-plugin.json").write_bytes(manifest_bytes)
    print(f"Package: {package} ({package.stat().st_size} bytes)")
    print(f"SHA-256: {digest}")


if __name__ == "__main__":
    main()
