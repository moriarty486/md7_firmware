# MD-7 firmware

Official firmware images for the MD-7 portable haptic synthesizer.

The updater at <https://machdevices.com/pages/firmware-update> reads
[`manifest.json`](manifest.json) from this repository and flashes any board
in one click from Chrome or Edge — no tools, no drivers, nothing uploaded.

| Board | Firmware | Port on the MD-7 | Image |
| --- | --- | --- | --- |
| **A** | Display, keys and playing modes | USB-C **Power In** | [`firmware/md7-board-a.bin`](firmware/md7-board-a.bin) |
| **B** | Motor control — FOC drivers and haptic discs | Front USB-C **under AUX2** | [`firmware/md7-board-b.bin`](firmware/md7-board-b.bin) |
| **C** | Sound engine — synth, sampler, sequencer, USB audio | USB-C **Data** | [`firmware/md7-board-c.bin`](firmware/md7-board-c.bin) |

All are merged images flashed at offset `0x0` (bootloader, partition table and
application in one file). The updater writes them at 460800 baud and resets the
board when done. Board A and Board C use the ESP32-S3 USB Serial/JTAG interface;
Board B is an ESP32 reached through its USB-UART bridge on the front service
port under AUX2. Each firmware answers the updater's `md7id? <token>` handshake
so the web page can tell the boards apart before flashing.

## manifest.json

The firmware page fetches `manifest.json` each time it loads, so the newest
files on the `main` branch are always what customers get.

```json
{
  "schema": 1,
  "product": "MD-7",
  "updated": "2026-12-25",
  "repository": "https://github.com/moriarty486/md7_firmware",
  "boards": {
    "a": {
      "name": "Board A",
      "role": "Display & keyboard",
      "port": "USB-C Power In",
      "version": "1.0.1",
      "released": "2026-12-25",
      "file": "firmware/md7-board-a.bin",
      "offset": 0,
      "size": 1934992,
      "sha256": "…",
      "project": "hello_world",
      "nvs": { "offset": 36864, "size": 24576 }
    }
  }
}
```

| Field | Meaning |
| --- | --- |
| `file` | Path of the image in this repository, relative to the manifest. |
| `offset` | Flash offset — always `0` for the merged image. |
| `size`, `sha256` | Identity of the exact bytes served. |
| `project` | ESP-IDF application project name inside the image. The updater reads the same field from the connected board before flashing — if it belongs to another board, the update stops before anything is erased. |
| `version` | Firmware version reported on the MD-7 under Settings → Firmware. |
| `nvs` | Byte range of the NVS user-data partition (`0x9000`, 24 KB on all three boards). The web updater splits the merged image around this range and skips writing it, so saved settings and calibration survive a one-click update. Ticking “Erase the entire flash before writing” in the manual installer opts into wiping it. |

## Updating the firmware

1. Build the three ESP-IDF projects (`idf.py build`):
   * Board A — `md7_display` (`lvgl_test`, target `esp32s3`)
   * Board B — `md7_foc` (`esp_stock_idf_foc`, target `esp32`)
   * Board C — `md7_sound_engine_amy` (`ml_synth_sampler_example`, target `esp32s3`)
2. Bump `FW_VERSION_*` in `main/core/fw_version.h` (Board A), `main/fw_version.h`
   (Board B) and `main/fw_version.h` (Board C), and add a `CHANGELOG.md` entry.
3. Merge the images and rewrite the manifest:

   ```sh
   python3 scripts/release.py \
     --board-a ../lvgl_test \
     --board-b ../esp_stock_idf_foc \
     --board-c ../ml_synth_sampler_example
   ```

   The script runs `esptool.py merge_bin` on each project's `build/flash_args`,
   copies the images to `firmware/`, and updates `manifest.json`.
4. Commit, tag and push. Attach all `.bin` files to the GitHub release so the
   version has a permanent home:

   ```sh
   git add firmware manifest.json CHANGELOG.md
   git commit -m "Firmware 1.1.0"
   git tag v1.1.0
   git push --follow-tags
   gh release create v1.1.0 firmware/md7-board-a.bin firmware/md7-board-b.bin firmware/md7-board-c.bin
   ```

## Flashing manually

The store updater is the only supported path, but the merged images also work
with esptool. Note that writing the merged image from `0x0` with esptool
overwrites the NVS user-data partition with `0xFF` — the web updater avoids this
by splitting the image around the manifest's `nvs` range:

```sh
esptool.py --chip esp32s3 write_flash 0x0 md7-board-a.bin
esptool.py --chip esp32   write_flash 0x0 md7-board-b.bin
esptool.py --chip esp32s3 write_flash 0x0 md7-board-c.bin
```

Board C's USB-C Data port is shared with USB-MIDI and USB-audio host mode. If
no serial port appears, put the sound engine into download mode first: hold
**BOOT0**, tap **EN**, release **BOOT0**. The same button sequence works for
every board — Board A and Board C use the left and right button pairs on the
front panel, and Board B uses the pair above and below the front USB-C service
port under AUX2.

## License

Firmware images and the manifest are © Mach Devices. Redistribution of the
binaries is permitted only for the purpose of flashing MD-7 hardware.
