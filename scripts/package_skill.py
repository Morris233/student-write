"""Build the installable StudentWrite ZIP from tracked package files only."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = Path("skills/student-write")


def build(version: str) -> Path:
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("expected vMAJOR.MINOR.PATCH")
    output = ROOT / "dist" / f"student-write-{version}.zip"
    output.parent.mkdir(exist_ok=True)
    entries = subprocess.check_output(
        ["git", "ls-files", "-z", "--", PACKAGE.as_posix()], cwd=ROOT
    ).decode("utf-8").split("\0")
    files = {}
    for name in sorted(filter(None, entries)):
        path = ROOT / name
        relative = path.relative_to(ROOT / PACKAGE)
        if not (relative.as_posix() in {"SKILL.md", "LICENSE"} or
                relative.match("references/*.md") or relative.match("scripts/*.py")):
            raise ValueError(f"unexpected package file: {name}")
        if path.is_symlink() or not path.resolve().is_relative_to(ROOT / PACKAGE):
            raise ValueError(f"unsafe package path: {name}")
        files["student-write/" + relative.as_posix()] = path.read_bytes().replace(b"\r\n", b"\n")
    required = {"student-write/SKILL.md", "student-write/LICENSE",
                "student-write/scripts/count_chinese_text.py"}
    if not required <= files.keys():
        raise ValueError("missing package files")
    for ref in re.findall(r"\]\((references/[^)]+)\)", files["student-write/SKILL.md"].decode()):
        if "student-write/" + ref not in files:
            raise ValueError(f"missing reference: {ref}")
    with ZipFile(output, "w") as archive:
        for name, content in files.items():
            info = ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)
    with ZipFile(output) as archive:
        if archive.namelist() != list(files) or any(
            archive.read(name) != data for name, data in files.items()
        ):
            raise ValueError("archive verification failed")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    path = build(parser.parse_args().version)
    print(hashlib.sha256(path.read_bytes()).hexdigest(), path.name)
