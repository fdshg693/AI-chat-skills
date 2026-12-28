"""Build the ZIP files that are uploaded to the chat apps (see README.md).

Usage: python build_zips.py [--out DIR]   (default: dist/ next to this file)

Every skill is packed in two layouts, because the apps document different ones:
  *-folder.zip  one top folder that holds the files
  *-root.zip    the files at the top of the ZIP
"""

import argparse
import json
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = {"": "probe-skill", "-meta": "probe-skill-meta"}


def read_skill(name: str) -> dict[str, bytes]:
    folder = HERE / name
    return {
        path.relative_to(folder).as_posix(): path.read_bytes()
        for path in sorted(folder.rglob("*"))
        if path.is_file() and "__pycache__" not in path.parts and path.name != ".DS_Store"
    }


def write_zip(path: Path, files: dict[str, bytes], top: str = "") -> None:
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(top + name, data)
    print(path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the ZIP files for the probes.")
    parser.add_argument("--out", type=Path, default=HERE / "dist")
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)

    manifest = json.loads((HERE / "chatgpt-plugin" / "plugin.json").read_text(encoding="utf-8"))
    for suffix, skill_name in SKILLS.items():
        skill = read_skill(skill_name)
        plugin_name = manifest["name"] + suffix
        plugin = {"plugin.json": json.dumps(manifest | {"name": plugin_name}, indent=2).encode()}
        plugin |= {f"skills/{skill_name}/{name}": data for name, data in skill.items()}
        for name, files in ((skill_name, skill), (plugin_name, plugin)):
            write_zip(out / f"{name}-folder.zip", files, top=f"{name}/")
            write_zip(out / f"{name}-root.zip", files)


if __name__ == "__main__":
    main()
