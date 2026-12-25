#!/usr/bin/env python3
"""Build the MD-7 firmware images served by the Mach Devices firmware updater.

Each MD-7 board is its own ESP-IDF project. The updater flashes one merged
image at 0x0, so this script merges bootloader + partition table + application
for Boards A, B and C, writes them to firmware/, and records their version,
size, SHA-256 and application project name in manifest.json.

Build all three ESP-IDF projects first (idf.py build), then run:

    python3 scripts/release.py

By default the project checkouts are expected next to this repository:
../lvgl_test (Board A), ../esp_stock_idf_foc (Board B) and
../ml_synth_sampler_example (Board C). Point at other checkouts with
--board-a / --board-b / --board-c.
"""

from __future__ import annotations

import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPOSITORY_URL = "https://github.com/moriarty486/md7_firmware"

BOARDS = [
    {
        "key": "a",
        "name": "Board A",
        "role": "Display & keyboard",
        "port": "USB-C Power In",
        "chip": "esp32s3",
        "default_project": "lvgl_test",
        "version_header": "main/core/fw_version.h",
        "image": "firmware/md7-board-a.bin",
    },
    {
        "key": "b",
        "name": "Board B",
        "role": "Motor control",
        "port": "USB-C under AUX2",
        "chip": "esp32",
        "default_project": "esp_stock_idf_foc",
        "version_header": "main/fw_version.h",
        "image": "firmware/md7-board-b.bin",
    },
    {
        "key": "c",
        "name": "Board C",
        "role": "Sound engine",
        "port": "USB-C Data",
        "chip": "esp32s3",
        "default_project": "ml_synth_sampler_example",
        "version_header": "main/fw_version.h",
        "image": "firmware/md7-board-c.bin",
    },
]


def find_esptool() -> str:
    for candidate in (
        os.environ.get("ESPTOOL"),
        shutil.which("esptool.py"),
        shutil.which("esptool"),
    ):
        if candidate and os.path.isfile(candidate):
            return candidate
    for pattern in (
        os.path.expanduser("~/.espressif/python_env/*/bin/esptool.py"),
        os.path.expanduser("~/.espressif/python_env/*/bin/esptool"),
    ):
        matches = sorted(glob.glob(pattern))
        if matches:
            return matches[-1]
    sys.exit("esptool not found: run from an ESP-IDF environment or set ESPTOOL.")


def read_flash_args(build_dir: str):
    path = os.path.join(build_dir, "flash_args")
    if not os.path.isfile(path):
        sys.exit(f"missing {path} — build the project first (idf.py build).")
    lines = [line.strip() for line in open(path, encoding="utf-8") if line.strip()]
    flags = lines[0].split()
    entries = []
    for line in lines[1:]:
        parts = line.split()
        if len(parts) < 2:
            continue
        entries.append((parts[0], parts[1]))
    return flags, entries


def merge_image(esptool: str, chip: str, build_dir: str, out_path: str):
    flags, entries = read_flash_args(build_dir)
    cmd = [esptool, "--chip", chip, "merge_bin", "-o", out_path] + flags
    for address, filename in entries:
        cmd += [address, filename]
    result = subprocess.run(cmd, cwd=build_dir, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"esptool merge_bin failed:\n{result.stdout}\n{result.stderr}")
    return entries


def app_project_name(build_dir: str, entries) -> tuple[str, str]:
    app = None
    for _, filename in entries:
        lower = os.path.basename(filename).lower()
        if "bootloader" in lower or "partition" in lower:
            continue
        app = filename
    if app is None:
        sys.exit(f"no application image listed in {build_dir}/flash_args")
    data = open(os.path.join(build_dir, app), "rb").read()
    desc = data[0x20:0x20 + 0x100]
    if len(desc) < 0x50 or struct.unpack_from("<I", desc, 0)[0] != 0xABCD5432:
        sys.exit(f"{app}: missing ESP-IDF application descriptor")
    project = desc[0x30:0x50].split(b"\0")[0].decode("utf-8", "replace")
    app_version = desc[0x10:0x30].split(b"\0")[0].decode("utf-8", "replace")
    return project, app_version


def read_fw_version(project_dir: str, header: str) -> str:
    path = os.path.join(project_dir, header)
    text = open(path, encoding="utf-8").read()

    def number(name: str) -> int:
        match = re.search(rf"#define\s+{name}\s+(\d+)", text)
        if not match:
            sys.exit(f"{path}: missing {name}")
        return int(match.group(1))

    return "%d.%d.%d" % (
        number("FW_VERSION_MAJOR"),
        number("FW_VERSION_MINOR"),
        number("FW_VERSION_PATCH"),
    )


def read_nvs_range(build_dir: str) -> dict:
    """Read the NVS partition offset and size from the generated partition table."""
    path = os.path.join(build_dir, "partition_table", "partition-table.bin")
    if not os.path.isfile(path):
        sys.exit(f"missing {path} — build the project first (idf.py build).")
    data = open(path, "rb").read()
    for pos in range(0, len(data) - 31, 32):
        if data[pos : pos + 2] == b"\xeb\xeb":
            break
        if data[pos : pos + 2] != b"\xaa\x50":
            continue
        # esp_partition_info_t: magic, type, subtype, offset, size, label, flags
        part_type = data[pos + 2]
        part_subtype = data[pos + 3]
        if part_type == 0x01 and part_subtype == 0x02:
            offset, size = struct.unpack_from("<II", data, pos + 4)
            return {"offset": offset, "size": size}
    sys.exit(f"{path}: no NVS data partition found")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--board-a", default=os.path.join(REPO_ROOT, "..", "lvgl_test"))
    parser.add_argument("--board-b", default=os.path.join(REPO_ROOT, "..", "esp_stock_idf_foc"))
    parser.add_argument("--board-c", default=os.path.join(REPO_ROOT, "..", "ml_synth_sampler_example"))
    parser.add_argument("--date", default=datetime.date.today().isoformat())
    args = parser.parse_args()

    esptool = find_esptool()
    projects = {"a": args.board_a, "b": args.board_b, "c": args.board_c}

    manifest = {
        "schema": 1,
        "product": "MD-7",
        "updated": args.date,
        "repository": REPOSITORY_URL,
        "boards": {},
    }

    for board in BOARDS:
        project_dir = os.path.abspath(projects[board["key"]])
        build_dir = os.path.join(project_dir, "build")
        out_path = os.path.join(REPO_ROOT, board["image"])
        os.makedirs(os.path.dirname(out_path), exist_ok=True)

        entries = merge_image(esptool, board["chip"], build_dir, out_path)
        project, app_version = app_project_name(build_dir, entries)
        data = open(out_path, "rb").read()
        nvs = read_nvs_range(build_dir)

        manifest["boards"][board["key"]] = {
            "name": board["name"],
            "role": board["role"],
            "port": board["port"],
            "version": read_fw_version(project_dir, board["version_header"]),
            "released": args.date,
            "file": board["image"],
            "offset": 0,
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "project": project,
            "nvs": nvs,
        }
        print(f"{board['name']}: {board['image']} "
              f"v{manifest['boards'][board['key']]['version']} "
              f"({len(data):,} bytes, app {app_version!r}, project {project!r})")

    manifest_path = os.path.join(REPO_ROOT, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2)
        handle.write("\n")
    print(f"wrote {manifest_path}")


if __name__ == "__main__":
    main()
