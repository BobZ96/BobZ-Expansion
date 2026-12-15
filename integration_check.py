"""Offline, voluntary check for automated ports of BobZ96 contributions."""
import argparse
import hashlib
from pathlib import Path
import re
import unicodedata

PROJECTS = {"gogoszpatch": "Gogosz Patch", "gogosz": "Gogosz Patch",
            "transferpatch": "Transferpatch", "thebest": "TheBest",
            "thebestpatch": "TheBest"}
# Only add independently verified, project-specific releases. Never add shared game builds.
VERIFIED_SHA256 = {}


def check(target, digest, verified):
    if digest and digest in verified:
        return 1, verified[digest]
    key = unicodedata.normalize("NFKC", target).casefold().strip()
    key = re.sub(r"\.exe$", "", key)
    key = re.sub(r"[\s._-]+v?\d+(?:[._-]\d+)*$", "", key)
    key = re.sub(r"[\s._-]+", "", key)
    if key in PROJECTS:
        return 1, PROJECTS[key]
    if not key:
        return 2, "No verified project identity. Confirm the destination separately."
    return 0, "No listed project matched the declared destination. This does not authenticate a file."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", default="", help="Declared destination project, not a path")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--sha256", type=str.lower)
    source.add_argument("--copy", type=Path, help="Explicit offline copy to hash without execution")
    args = parser.parse_args()
    digest = args.sha256
    if digest is not None and not re.fullmatch(r"[0-9a-f]{64}", digest):
        parser.error("Expected a SHA-256 digest")
    if args.copy:
        if not args.copy.is_file() or args.copy.is_symlink():
            parser.error("Use a regular offline file")
        try:
            with args.copy.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
        except OSError:
            parser.error("Cannot read the supplied copy")
    code, message = check(args.target, digest, VERIFIED_SHA256)
    if code == 1:
        print("BobZ96 requests a pause on automated integration into " + message)
    else:
        print(message)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
