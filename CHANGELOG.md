# Changelog

## 1.0.3 — 2026-12-25

**Board C**

- Reports version 1.0.3 to Board A (Settings → Firmware) and to the web
  updater.

## 1.0.2 — 2026-12-25

**Board A**

- Settings → Firmware page shows three large colored tiles (Board A dark
  green, Board B yellow, Board C blue) with only the board name and version.
- Both WS2812 LEDs flanking AUX2 softly alternate in white while the firmware
  page is open.
- Board B and Board C versions are live-polled every 1 s while the firmware
  page is open; polling stops when the page is closed.
- Reports version 1.0.2.

**Board C**

- Reports version 1.0.2 to Board A (Settings → Firmware) and to the web
  updater.

## 1.0.0 — 2026-12-24 (updated 2026-12-25)

First public firmware release, served by the Mach Devices firmware updater.

**All boards**

- USB console handshake (`md7id? <token>` → `MD7ID:<A|B|C>:<version>:<token>`)
  so the web updater can identify the connected board and block wrong-port
  flashing before erasing anything.
- One-click updates preserve the NVS user-data partition on Boards A, B and C,
  so saved settings, presets, sequencer data and motor calibration survive an
  update. The manifest records each board's NVS range for the updater.

**Board B — Motor control**

- SimpleFOC motor firmware for the two haptic discs, updated through the front
  USB-C service port under AUX2.
- Reports version 1.0.0 to Board A (Settings → Firmware) and to the web updater.

**Board A — Display & keyboard**

- 1.65-inch IPS interface, 13 keys, Fn and AUX buttons, 18 guidance LEDs
- Free Play, Drum Looper, Beat & Sampler, Sequencer, Turntable, MIDI / USB,
  Settings
- FOC disc feel modes and the motor calibration pages

**Board C — Sound engine**

- 258 built-in sounds, 21 drums, eight-voice sample playback
- 102 user sample slots with WAV trim and USB-mic recording
- 4-track sequencer, 16-step drum looper, Turntable deck
- USB-MIDI + HID, BLE-MIDI + HID, USB-audio host mode
- Reports version 1.0.0 to Board A (Settings → Firmware)
