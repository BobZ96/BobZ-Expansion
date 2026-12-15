"""Audit the staged snapshot. Review every commit separately before pushing."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args], cwd=Path(__file__).resolve().parent)


def audit():
    approved = set(git("show", ":.gitignore").decode().splitlines())
    flags = []
    entries = git("ls-files", "--stage", "-z").split(b"\0")
    objects = b"".join(e.split()[1] + b"\n" for e in entries if e and e.startswith(b"100"))
    from io import BytesIO
    stream = BytesIO(subprocess.check_output(["git", "cat-file", "--batch"], input=objects,
                                            cwd=Path(__file__).resolve().parent))
    for entry in entries:
        if not entry:
            continue
        metadata, name = entry.decode().split("\t", 1)
        mode, oid, stage = metadata.split()
        if not mode.startswith("100"):
            flags.append(name)
            continue
        key, kind, size = stream.readline().split()
        data = stream.read(int(size))
        if stream.read(1) != b"\n" or key.decode() != oid or kind != b"blob" or stage != "0":
            sys.exit("Unexpected index entry " + name)
        if name == "bobz-conmebol.png":
            if hashlib.sha256(data).hexdigest() != "70bc91229923d94d1feec85228f34761a975a23aca075582fb34a6b43caf970e":
                flags.append(name)
            continue
        if "!/" + name not in approved or not re.search(
                r"(?:\.(?:c|h|lua|in|json|md|patch|py|txt)|^LICENSE(?:-MIT)?|^\.git(?:ignore|attributes))$", name):
            flags.append(name)
            continue
        try:
            value = data.decode("utf8")
        except UnicodeError:
            flags.append(name)
            continue
        if re.search(r"\x00|[A-Z]:[\\/]Users[\\/]|/[h]ome/[^/\s]+/|gh[pousr]_[\w]{30,}|github_pat_[\w]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|^version https://git-lfs", value, re.I | re.M):
            flags.append(name)
    if flags:
        sys.exit("Review staged files: " + ", ".join(flags))
    print("Staged file types, paths, encoding, artwork and basic secret checks passed.")


if __name__ == "__main__":
    audit()
