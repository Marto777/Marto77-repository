# tuff-edits

A small engine for vertical (1080x1920) "aura" / hype edits of Minecraft SMP footage, cut to a phonk beat.

## How it works

1. **Clips.** Cut 15–60 s pieces out of the long source videos and save them to `work/clips/`.
   `tools/fetch.sh NAME URL` downloads a clip and builds a contact sheet, so you can pick timestamps.
2. **Music.** Put a track in `work/music/`.
   `python3 tuff_edit.py --beats track.mp3` prints the tempo, the drop and the beat times.
3. **Recipe.** A JSON file in `recipes/` describes the edit:
   - the intro shots, the voice line and the word-by-word captions before the drop;
   - the title card at the drop;
   - the montage shots, each lasting N beats.
4. **Render.**
   - `python3 tuff_edit.py recipes/02_the_mafia.json --preview` renders at half resolution, fast.
   - Drop `--preview` for the final 1080x1920 30 fps H.264 file in `out/`.

## Effects

- Per-shot speed ramps (fast → slow → fast) with motion blur from the 60 fps source.
- Impact shake and zoom punch on every cut, RGB split, and a white flash on the drop.
- Contrast/black crush, saturation, vignette and grain.
- A blurred background fill behind the framing modes `wide`, `cine`, `square` and `tall`; `full` fills the whole screen.
- Pixel-font (Silkscreen, OFL) captions and a glitch title card.
- A synthesized riser and boom at the drop.
- Loudness-matched voice and music with a soft limiter.

## Recipe keys (most used)

### Top level

| Key | What it sets |
|---|---|
| `music`, `music_offset`, `drop` | the track, where it starts, and the drop time |
| `bpm` | forces a beat grid anchored on the drop |
| `intro_music_volume`, `music_level`, `voice_level` | the mix |
| `crf`, `maxrate` | output quality and file-size cap |

### Each intro or montage shot

| Key | What it sets |
|---|---|
| `clip`, `start` | the source clip and where in it to start |
| `dur` (intro) or `beats` (montage) | how long the shot lasts |
| `mode` | framing: `wide`, `cine`, `square`, `tall` or `full` |
| `focus` | the crop centre as `[x, y]`, from 0 to 1 |
| `zoom` | crops in, e.g. to hide a HUD |
| `speed`, `ramp` | playback speed and the speed ramp |
| `push`, `shake`, `punch`, `split` | per-shot effect amounts |

### Text and effects

| Key | What it sets |
|---|---|
| `voice` | `[{clip, start, dur, at, volume, fade_in, fade_out}]` (fades default to 0.06 s and 0.15 s) |
| `captions` | `[{text, t, dur, color, size, y}]` |
| `title` | `{text, sub, dur, size}` |
| `flash_on_shots` | indices into the full shot list, intro shots included |

## Story edits (60–90 s)

A story edit uses a long intro instead of a 5-second hook. `recipes/03_build.py` builds one from Python, because a story recipe has dozens of voice lines and captions.

It runs in four parts:

1. **Cold open:** a single shocking line over a black screen.
2. **Act 1 (lore):** the narration over the creator's own cinematic shots, with a choir/orchestral music bed under it.
3. **Act 2 (tension):** the dialogue, while the phonk intro builds, then a moment of silence.
4. **Act 3 (the drop):** a fast montage and an end card.

### Extra recipe keys

| Key | What it does |
|---|---|
| `beds` | `[{file, at, offset, dur, level, fade_in, fade_out, lowpass}]` adds extra music under the story. `lowpass` (Hz) muffles it, e.g. under a cold open that opens up at the title. |
| `duck_under_voice` | From 0 to 1. The music dips while someone speaks. `duck_window` and `duck_smooth` (seconds) set how slowly it dips and comes back. |
| `music_curve` | `[[t, gain], ...]` sets the volume of the main track before the drop, e.g. for the build-up and the silence before the drop. |
| `music_offset` < 0 | The main track starts that many seconds into the edit. |
| `sfx` | `[{type: boom, riser, whoosh or drone, t, volume, dur}]` adds synthesized effects. A drone is a low rumble for silences. |
| `flashes` | `[t, ...]` adds white flashes at output times. |
| `cards` | `[{text, sub, t, dur, y, size}]` adds title cards at any time. |
| `bg` | Per shot or global. Set to `"black"` for a cinema letterbox instead of the blurred fill. |
| `fade_in`, `fade_out` | Per shot: fade from or to black. |
| `black: true` | Per shot: an empty black frame, e.g. for a cold open. |
| `tilt` | Per shot: the amount of rotation on the cut. |
| `style: "sub"` | Per caption, or `caption_style` globally: calm subtitles with no pop. Their size is set by `sub_size`. |

### Clean voice lines

Voice lines taken straight from a video carry its background music, so the music jumps every time a line starts or ends. Use the speech alone instead:

1. `tools/vocals.sh NAME...` separates the speech of `work/clips/NAME.mp4` from its music with Demucs and writes `work/vocals/NAME.wav`. It needs `pip install demucs soundfile` and network access to `dl.fbaipublicfiles.com` for the model.
2. In `03_build.py`, `line()` takes the voice from that file and moves each cut into the silence around the words (`snap()`), so no word is clipped. It also adds short fades.
3. Take a long narration as one continuous clip, so that no line ends on the edge of a clip.

`python3 tuff_edit.py RECIPE --audio-only` writes only the mix (`OUT_mix.wav`), which is useful for checking the sound in seconds.

`tools/words2captions.py` turns word timings from a transcript (vidIQ `transcribe_media`) into caption chunks. The word timings live in `recipes/words/`.

## Needs

`ffmpeg` and Python 3 with `numpy`, `opencv-python` and `Pillow`.

Footage belongs to its creators. Credit them in every post.
