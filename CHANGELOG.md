# Changelog

## 1.0.5 — 2027-01-01

**New in 1.0.5 compared with 1.0.3**

- **One cable for power and USB MIDI.** The USB-C Power In port can now also
  connect to a computer as a USB-MIDI device, so the MD-7 Editor and MIDI
  software see the instrument while it is powered from the same cable.
- **Drum Looper swing and editor control.** C# and D# set the looper swing
  (50–75%); the MD-7 Editor can read and change the looper's pattern,
  transport, tempo and voices.
- **More Settings, easier navigation.** The Settings and mode menus scroll
  smoothly with a position indicator. Free Play is now called Synthesizer in
  the mode menu, and Settings adds Dual Audio Output, Firmware Update and
  Developer pages (MIDI Clock and Debug Mode).
- **Independent volumes.** Each mode has its own volume, and a background
  Turntable record keeps its own level when you change the Synthesizer or
  another mode's volume.
- **Turntable fixes.** No pop when you hold the record to a complete stop or
  slowly start it again, no crackle during fast back-and-forth nudging, and the
  cue point stays exact after nudging or returning from the Fn menu.
- **Boot status.** A smoother animated progress bar, and clear white error codes
  (E01 Board B / FOC, E02 Board C, E03 both) if a board fails to start.

**Board A — Display & keyboard**

- Free Play is now called **Synthesizer** in the mode menu.
- The mode menu and Settings list scroll with larger rows and a position
  indicator.
- Drum Looper: C# and D# adjust swing from 50% to 75%, saved with the pattern.
  In the sound menu they still set the volume.
- Drum Looper: the MD-7 Editor can now read and change the pattern, transport,
  tempo and voices.
- Settings: new **Dual Audio Output** setting keeps the speaker and headphones
  playing together. With USB-Audio streaming it plays the USB device and the
  local speaker or headphones together; the volume dial controls both.
- Settings: the **Firmware Update** page now releases every board's USB port
  while it is open so the web updater can find all three boards.
- Settings: new **Developer** page with **MIDI Clock** (Internal / Send /
  External) and **Debug Mode**. Debug Mode OFF runs USB MIDI on Power In; ON
  stops USB MIDI and keeps Board A's serial port visible for VS Code and the
  web updater. Both settings are saved across restarts and updates.
- Settings: `LED Bright` is now `LED Brightness`, and `Disc Notch Zero` is now
  `Set Disc Zero Point`.
- **USB MIDI on Power In**: one cable can power the MD-7 and connect it to a
  computer as a USB-MIDI device. MIDI starts automatically about 10 seconds
  after power-on unless the serial console is in use. A debug serial console is
  included alongside MIDI by default.
- **Independent mode volumes**: synth modes and the Turntable record have
  separate levels for speaker, headphones and USB. Changing the current mode's
  volume no longer changes a background Turntable WAV's volume.
- Sound FX browser: M1 now selects the octave (-2 to +2). Leaving the browser
  returns the Synthesizer's M0 octave knob to the selected octave.
- Notes no longer stick when a key is held while opening the Fn menu; releasing
  it sends note-off without stopping background playback.
- Boot screen: larger green MD-7 logo, smoother animated progress bar, and
  white error codes if Board B/FOC or Board C fails to start (the logo is
  hidden while an error code is shown).
- Turntable: re-anchors the record position when playback resumes or restarts,
  so the cue does not jump after the Fn menu or a background restart.

**Board C — Sound engine**

- **Turntable streaming**: larger read-ahead buffer and reuse of buffered audio
  when the platter changes direction. Fast scratching and back-spinning no
  longer crackle or drop out.
- **Stop/restart and cue fixes**: smooth 30 ms fade on stop/restart and 20 ms
  click smoothing on audible position corrections. No pop when holding the
  record to a complete stop or slowly restarting, and the cue stays aligned to
  the platter.
- **Independent source volumes**: separate synth and Turntable deck levels in
  the mixer, with codec and USB output at full scale. Changing a mode's volume
  does not affect a background Turntable WAV.
- **Dual Audio Output**: when enabled, USB audio also plays through the local
  speaker or headphones (headphones take over when plugged) and follows the
  USB-Audio volume.
- **USB update mode**: while Settings → Firmware is open, the Data port returns
  to its serial console for the updater. Saved USB-Audio / USB-MIDI roles are
  preserved and return on the next normal start.
- **Power In MIDI relay**: accepts MIDI and editor SysEx from the Power In port
  as a third MIDI source, and routes replies and the screen mirror to the host
  that last asked. Larger UART buffering keeps editor card writes reliable.

**Board B — Motor control**

- No changes in 1.0.5; Board B remains on 1.0.3.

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
