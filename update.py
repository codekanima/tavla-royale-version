#!/usr/bin/env python3
"""Checks version.json, and changes the version a store has.

    python3 update.py check
    python3 update.py set android 1.1.0
"""
import json
import re
import sys

FILE = "version.json"
STORES = {"android": "https://play.google.com/", "ios": "https://apps.apple.com/"}


def parts(version):
    if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        sys.exit(f"error: {version!r} is not a version like 1.1.0")
    return [int(n) for n in version.split(".")]


def check(data):
    if not isinstance(data, dict) or not data:
        sys.exit("error: no stores in the file")
    for name, entry in data.items():
        if name not in STORES or not isinstance(entry, dict):
            sys.exit(f"error: bad entry {name!r}")
        if not str(entry.get("url", "")).startswith(STORES[name]):
            sys.exit(f"error: the {name} url must start with {STORES[name]}")
        if parts(entry.get("minimum")) > parts(entry.get("latest")):
            sys.exit(f"error: the {name} minimum is above latest, a version that is not in the store")


def main(args):
    with open(FILE, encoding="utf-8") as f:
        data = json.load(f)
    if args[:1] == ["set"] and len(args) == 3:
        name, version = args[1], args[2].strip()
        if name not in data:
            sys.exit(f"error: {FILE} has no {name!r} entry; add one with its store link first")
        if parts(version) < parts(data[name]["latest"]):
            sys.exit(f"error: {version} is older than {data[name]['latest']}; edit {FILE} by hand to go back")
        data[name]["latest"] = version
    elif args != ["check"]:
        sys.exit(__doc__)
    check(data)
    if args[0] == "set":
        with open(FILE, "w", encoding="utf-8") as f:
            f.write(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))


main(sys.argv[1:])
