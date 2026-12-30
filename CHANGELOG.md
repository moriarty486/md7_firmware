# Changelog

## 1.0.3 — 2026-12-30

**Board A — Display & keyboard**

- Turntable scratching and back-spinning feel smoother and follow your hand
  more closely, and closing the Fn menu no longer disturbs the record.
- Plugging in a USB speaker or headset now shows `Loading...` in the Fn volume
  popup and `LOADING...` on the Free Play volume control while it starts up.
- Chinese and other non-English WAV file names now appear at the same text
  size as English names on the Turntable and file browser pages.
- The record now starts at the pitch set with the M0 knob right away, instead
  of briefly playing at normal speed first.

**Board B — Motor control**

- Fixed the playback speed fluctuating when you pause the turntable and start
  it again — the record now returns to the correct speed immediately.

**Board C — Sound engine**

- Fast backward scratching no longer produces popping or crackling sounds.
- A USB-C speaker or headset plugged in after the MD-7 is switched on is now
  detected automatically — no need to restart the MD-7.
- USB audio connects more reliably, and the screen shows a loading state while
  a newly plugged-in device is starting up.
- Improved overall stability: fewer audio glitches, steadier timing and more
  reliable playback across the Turntable, Sequencer and WAV player.

## 1.0.1 — 2026-12-25

**Board A — Display & keyboard**

- Corrected drum looper and sequencer BPM/timing by running one step per 16th
  note; updated loop lengths, sequencer UI and manuals, and migrated saved
  beat-based patterns without changing their musical timing.
- Added remote AUX test commands.
- Settings → Firmware page shows Board A/B/C versions in large themed tiles
  (dark green, yellow, blue), with Board B and Board C live-polled every 1 s
  while the page is open.
- Both WS2812 LEDs flanking AUX2 softly alternate white as the back cue on the
  firmware page.

**Board C — Sound engine**

- Added 24-bit and 32-bit PCM WAV parsing and conversion.
- Improved streamed playback prefetching and scrub handling, primed the audio
  buffer before DJ playback starts, and froze the playhead at zero rate;
  clarified sequencer timing.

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
