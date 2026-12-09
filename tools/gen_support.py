#!/usr/bin/env python3
"""Generate the multilingual manual from SmartSandbox's own localization tables.

The app keeps help text as Chinese source strings and translates them at runtime
through TextKeys.cs + Strings/*/Resources.resw.  This script reuses exactly those
tables so the website manual can never drift from the in-app Help page.

Usage:
    python tools/gen_support.py
    python tools/gen_support.py --source D:/software/SmartSandbox/src/SmartSandbox
"""

from __future__ import annotations

import argparse
import html
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

LANGUAGES = {
    "en-US": ("EN-US", "English"),
    "cs": ("CS", "Čeština"),
    "de": ("DE", "Deutsch"),
    "es": ("ES", "Español"),
    "fr": ("FR", "Français"),
    "it": ("IT", "Italiano"),
    "ja": ("JA", "日本語"),
    "ko": ("KO", "한국어"),
    "pl": ("PL", "Polski"),
    "pt-BR": ("PT-BR", "Português (Brasil)"),
    "ru": ("RU", "Русский"),
    "tr": ("TR", "Türkçe"),
    "zh-Hans": ("ZH-HANS", "简体中文"),
    "zh-Hant": ("ZH-HANT", "繁體中文"),
}

MEDIA = {
    "overview.png": "01-main.png",
    "toolbar.png": "02-2d.png",
    "locate.png": "04-locate.png",
    "draw.png": "05-draw.png",
    "table.png": "08-table.png",
    "timeline.png": "11-timeline.png",
    "settings.png": "13-settings.png",
    "help.png": "14-help.png",
}

KEY_RE = re.compile(r'^\s*\["(.*)"\]\s*=\s*"([A-Za-z0-9_]+)",\s*$')
NS = {"x": "http://www.w3.org/2000/OSD"}


def unescape(text: str) -> str:
    """Undo the C# string escaping used in TextKeys.cs."""
    return text.replace('\\"', '"').replace("\\\\", "\\")


def read_keys(source: Path) -> dict[str, str]:
    keys: dict[str, str] = {}
    for line in (source / "Localization/TextKeys.cs").read_text(encoding="utf-8").splitlines():
        match = KEY_RE.match(line)
        if match:
            keys[unescape(match.group(1))] = match.group(2)
    return keys


def read_resw(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    tree = ET.parse(path)
    for data in tree.getroot().findall("data"):
        name = data.attrib.get("name")
        value = data.find("value")
        if name and value is not None and value.text is not None:
            values[name] = value.text
    return values


def translate(text: str, keys: dict[str, str], table: dict[str, str], english: dict[str, str]) -> str:
    key = keys.get(text)
    if not key:
        return text
    return table.get(key) or english.get(key) or text


def prepare_media(source: Path) -> None:
    target = ROOT / "help/media"
    target.mkdir(parents=True, exist_ok=True)
    screenshots = source.parent.parent / "docs/store-screens/en-us"
    for target_name, source_name in MEDIA.items():
        src = screenshots / source_name
        if not src.exists():
            print(f"  ! missing screenshot: {src}")
            continue
        with Image.open(src) as image:
            image = image.convert("RGB")
            image.thumbnail((1100, 1100), Image.Resampling.LANCZOS)
            image.save(target / target_name, "PNG", optimize=True)


def render(source: Path) -> None:
    keys = read_keys(source)
    english = read_resw(source / "Strings/EN-US/Resources.resw")
    lines = (HERE / "help_source.md").read_text(encoding="utf-8").splitlines()

    nav = " · ".join(
        f"[{label}](help-{code}.md)" for code, (_, label) in LANGUAGES.items()
    )

    for code, (folder, _) in LANGUAGES.items():
        table = read_resw(source / f"Strings/{folder}/Resources.resw")
        out: list[str] = []

        for raw in lines:
            if not raw.strip():
                out.append("")
                continue
            if raw == "@hr":
                out.append("---")
                continue
            kind, _, rest = raw.partition(" ")
            if kind == "@raw":
                out.append(rest)
            elif kind == "@img":
                alt, _, name = rest.partition("|")
                out.extend(["", f"![{translate(alt, keys, table, english)}](media/{name})", ""])
            elif kind in {"@h1", "@h2", "@h3", "@p", "@b", "@b2"}:
                if kind.startswith("@h") and out and out[-1] != "":
                    out.append("")
                translated = translate(rest, keys, table, english)
                prefix = {
                    "@h1": "# ",
                    "@h2": "## ",
                    "@h3": "### ",
                    "@p": "",
                    "@b": "- ",
                    "@b2": "  - ",
                }[kind]
                out.append(prefix + translated)
            else:
                out.append(raw)

        # Put the language switcher right after the title and intro.
        insert_at = 2
        out[insert_at:insert_at] = ["", f"*{nav}*", ""]
        target = ROOT / "help" / f"help-{code}.md"
        target.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
        print(f"  wrote {target.name} ({len(out)} lines)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source",
        type=Path,
        default=Path("D:/software/SmartSandbox/src/SmartSandbox"),
        help="SmartSandbox application source directory",
    )
    args = parser.parse_args()
    prepare_media(args.source)
    render(args.source)


if __name__ == "__main__":
    main()
