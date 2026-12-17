# Technical notes from the Real Hearth pilot

What worked for the first recorded sound in Where Stars Hatch (December 2026), and what failed first. Read before writing a recipe or wiring a sound into the game.

## Editing a loop

- **Window.** Cut a stretch with no handling noise, voices or obvious events at the ends. For the hearth this was 1.5–59.2 s of a 64 s original.
- **Rumble.** A gentle 45 Hz high-pass removed room and wind rumble without thinning the fire.
- **Snaps.** Real fires throw single-sample snaps 44–48 dB above the bed. An RMS detector with a 2 ms window misses them, so loudness targets clip. A peak-driven softener works: a 1 ms max detector, a 5 ms minimum filter, instant attack and a 60 ms release, softening only what rises more than a set number of dB above the local bed. Tune that ceiling by how often it acts. The accepted hearth used 32 dB, softening 2.5% of the time, about nine events a minute. At 24 dB it acted 10% of the time and flattened the fire.
- **Loop.** Crossfade the end into the start over a few seconds (2.5 s for the hearth) in the recipe, so the file itself is a seamless loop.
- **Level.** Normalize to integrated loudness, not peak. The hearth masters sit at −35 LUFS. At −30 and −33 they hit 0 dBFS true peak. Assert true peak ≤ −1 dBFS in the recipe so a bad build fails.
- **Reproducibility.** Rebuild the master and compare bytes before handing it on.

## Shipping it in the game

- **Format.** AAC-LC at 192 kbps in `.m4a`, made with `ffmpeg -c:a aac -b:a 192k -movflags +faststart -map_metadata -1 -fflags +bitexact`. It plays on iPhone Safari and stays within about ±0.5 dB of the master across bands. Compare band energies after encoding.
- **Seamless looping on phones.** Compressed audio carries encoder padding, so `buffer.loop` can click or gap. Instead, decode once, trim to the sounded range, and schedule overlapping copies with a short equal-power crossfade (0.4 s) from the game's timer. The game's `game/src/core/loop.js` has the helpers, with tests, and `game/src/platform/audio.js` has an ambience bus with `ambience(name, on)`.
- **Size.** The single test page has a 16 MiB limit, and it's nearly full. Recordings go in the hosted build only, and the game stays quiet without them.
- **Level against the music.** Measure, don't guess. Tap the output in headless Chromium with an analyser and compare the mean RMS of the music alone with the sound alone. The hearth measured 9 dB under the night garden music at gain 1. Gain 1.6, about 5 dB under, was right first time on Serena's phone.
- **Deploy.** The deploy workflow runs only when its `paths` match, so add the audio folder.
