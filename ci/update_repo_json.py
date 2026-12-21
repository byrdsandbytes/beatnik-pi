#!/usr/bin/env python3
"""Add (or replace) a release entry in beatnik-repo.json.

Input is the build metadata file produced by build-image.yml and attached to the
GitHub release as beatnik-os-<version>[-<suite>].meta.json:

    {
      "version": "<tag>",                      # the pushed git tag, e.g. v0.9.0
      "suite": "bookworm",                     # optional, defaults to bookworm
      "file": "beatnik-os-<tag>.img.xz",       # optional, derived from version/suite
      "img_size": 123, "img_sha256": "...",
      "xz_size": 45,   "xz_sha256": "..."
    }

The Bookworm image is the default and keeps the plain name "Beatnik OS <tag>".
Any other suite gets its own entry, "Beatnik OS <tag> (Trixie, unstable)", listed
right after the Bookworm entry of the same version and labelled unstable in name
and description.
"""

import argparse
import datetime
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_JSON_PATH = os.path.join(REPO_ROOT, "beatnik-repo.json")
REQUIRED_KEYS = ("version", "img_size", "img_sha256", "xz_size", "xz_sha256")

DEFAULT_SUITE = "bookworm"
DEFAULT_DESCRIPTION = "Custom Image for Beatnik Pi, a Raspberry Pi based streamer."
DEFAULT_DEVICES = ["pi5-64bit", "pi4-64bit", "pi3-64bit"]


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--meta", required=True, help="Path to the build metadata JSON")
    parser.add_argument("--release-date", help="YYYY-MM-DD, defaults to today (UTC)")
    return parser.parse_args()


def load_meta(path):
    with open(path, "r", encoding="utf-8") as f:
        meta = json.load(f)
    missing = [k for k in REQUIRED_KEYS if meta.get(k) in (None, "")]
    if missing:
        sys.exit(f"Metadata file {path} is missing: {', '.join(missing)}")
    meta.setdefault("suite", DEFAULT_SUITE)
    return meta


def base_name(version):
    return f"Beatnik OS {version}"


def entry_name(version, suite):
    if suite == DEFAULT_SUITE:
        return base_name(version)
    return f"{base_name(version)} ({suite.capitalize()}, unstable)"


def image_file(meta):
    if meta.get("file"):
        return meta["file"]
    suffix = "" if meta["suite"] == DEFAULT_SUITE else f"-{meta['suite']}"
    return f"beatnik-os-{meta['version']}{suffix}.img.xz"


NAME_RE = re.compile(r"^Beatnik OS (?P<version>\S+)(?: \((?P<suite>[A-Za-z]+)[^)]*\))?$")


def entry_key(name):
    """(version, suite) parsed from an entry name, or None for a foreign name.

    "Beatnik OS v0.8.4"                    -> ("v0.8.4", "bookworm")
    "Beatnik OS v0.8.4 (Trixie)"           -> ("v0.8.4", "trixie")
    "Beatnik OS v0.8.4 (Trixie, unstable)" -> ("v0.8.4", "trixie")
    """
    m = NAME_RE.match(name or "")
    if not m:
        return None
    return m.group("version"), (m.group("suite") or DEFAULT_SUITE).lower()


def is_base_entry(entry):
    """True for a Bookworm entry."""
    key = entry_key(entry.get("name"))
    return key is not None and key[1] == DEFAULT_SUITE


def pick_template(os_list):
    """The newest Bookworm entry provides description, icon and devices."""
    for entry in os_list:
        if is_base_entry(entry):
            return entry
    return os_list[0] if os_list else {}


def build_entry(meta, template, release_date):
    version = meta["version"]
    suite = meta["suite"]
    repo_slug = os.environ.get("GITHUB_REPOSITORY", "byrdsandbytes/beatnik-pi")
    description = template.get("description", DEFAULT_DESCRIPTION)
    if suite != DEFAULT_SUITE:
        description = (f"{description} Unstable: based on Raspberry Pi OS {suite.capitalize()}, "
                       "not yet fully tested. Choose the Bookworm image if unsure.")
    return {
        "name": entry_name(version, suite),
        "description": description,
        "icon": template.get("icon", ""),
        "url": f"https://github.com/{repo_slug}/releases/download/{version}/{image_file(meta)}",
        "extract_size": int(meta["img_size"]),
        "extract_sha256": meta["img_sha256"],
        "image_download_size": int(meta["xz_size"]),
        "image_download_sha256": meta["xz_sha256"],
        "release_date": release_date,
        "init_format": "systemd",
        "devices": template.get("devices", DEFAULT_DEVICES),
    }


def same_version(entry, version):
    key = entry_key(entry.get("name"))
    return key is not None and key[0] == version


def main():
    args = parse_args()
    meta = load_meta(args.meta)
    release_date = args.release_date or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    with open(REPO_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    os_list = data.get("os_list", [])
    entry = build_entry(meta, pick_template(os_list), release_date)

    # Re-running for the same version and suite replaces the entry instead of
    # duplicating it, even if the label after the suite changed. All entries of
    # this version move to the top, Bookworm first, so the order is the same
    # whichever suite is added first.
    key = (meta["version"], meta["suite"])
    others = [e for e in os_list if entry_key(e.get("name")) != key]
    this_version = [e for e in others if same_version(e, meta["version"])] + [entry]
    this_version.sort(key=lambda e: (not is_base_entry(e), e["name"]))
    rest = [e for e in others if not same_version(e, meta["version"])]
    data["os_list"] = this_version + rest

    with open(REPO_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")

    print(f"Added {entry['name']} to {REPO_JSON_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
