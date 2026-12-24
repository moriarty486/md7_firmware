# MD-7 firmware

Official firmware images for the MD-7 portable haptic synthesizer.

The updater at <https://machdevices.com/pages/firmware-update> reads
[`manifest.json`](manifest.json) from this repository and flashes either board
in one click from Chrome or Edge — no tools, no drivers, nothing uploaded.

| Board | Firmware | Port on the MD-7 | Image |
| --- | --- | --- | --- |
| **A** | Display, keys and playing modes | USB-C **Power In** | [`firmware/md7-board-a.bin`](firmware/md7-board-a.bin) |
| **C** | Sound engine — synth, sampler, sequencer, USB audio | USB-C **Data** | [`firmware/md7-board-c.bin`](firmware/md7-board-c.bin) |

Both are merged images flashed at offset `0x0` (bootloader, partition table and
application in one file). The updater writes them through the ESP32-S3 USB
Serial/JTAG interface at 460800 baud and resets the board when done.

## manifest.json

The firmware page fetches `manifest.json` each time it loads, so the newest
files on the `main` branch are always what customers get.

```json
{
  "schema": 1,
  "product": "MD-7",
  "updated": "2026-12-24",
  "repository": "https://github.com/moriarty486/md7_firmware",
  "boards": {
    "a": {
      "name": "Board A",
      "role": "Display & keyboard",
      "port": "USB-C Power In",
      "version": "1.0.0",
      "released": "2026-12-24",
      "file": "firmware/md7-board-a.bin",
      "offset": 0,
      "size": 1934256,
      "sha256": "…",
      "project": "hello_world"
    }
  }
}
```

| Field | Meaning |
| --- | --- |
| `file` | Path of the image in this repository, relative to the manifest. |
| `offset` | Flash offset — always `0` for the merged image. |
| `size`, `sha256` | Identity of the exact bytes served. |
| `project` | ESP-IDF application project name inside the image. The updater reads the same field from the connected board before flashing — if it belongs to the other board, the update stops before anything is erased. |
| `version` | Firmware version reported on the MD-7 under Settings → Firmware. |

## Updating the firmware

1. Build the two ESP-IDF projects (`idf.py build`):
   * Board A — `md7_display` (`lvgl_test`)
   * Board C — `md7_sound_engine_amy` (`ml_synth_sampler_example`)
2. Bump `FW_VERSION_*` in `main/core/fw_version.h` (Board A) and
   `main/fw_version.h` (Board C), and add a `CHANGELOG.md` entry.
3. Merge the images and rewrite the manifest:

   ```sh
   python3 scripts/release.py \
     --board-a ../lvgl_test \
     --board-c ../ml_synth_sampler_example
   ```

   The script runs `esptool.py merge_bin` on each project's `build/flash_args`,
   copies the images to `firmware/`, and updates `manifest.json`.
4. Commit, tag and push. Attach both `.bin` files to the GitHub release so the
   version has a permanent home:

   ```sh
   git add firmware manifest.json CHANGELOG.md
   git commit -m "Firmware 1.1.0"
   git tag v1.1.0
   git push --follow-tags
   gh release create v1.1.0 firmware/md7-board-a.bin firmware/md7-board-c.bin
   ```

## Flashing manually

The store updater is the only supported path, but the merged images also work
with esptool:

```sh
esptool.py --chip esp32s3 write_flash 0x0 md7-board-a.bin
```

Board C's USB-C Data port is shared with USB-MIDI and USB-audio host mode. If
no serial port appears, put the sound engine into download mode first: hold
**BOOT**, tap **RESET**, release **BOOT**.

## License

Firmware images and the manifest are © Mach Devices. Redistribution of the
binaries is permitted only for the purpose of flashing MD-7 hardware.
