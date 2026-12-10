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
| `voice` | `[{clip, start, dur, at, volume}]` |
| `captions` | `[{text, t, dur, color, size, y}]` |
| `title` | `{text, sub, dur, size}` |
| `flash_on_shots` | indices into the full shot list, intro shots included |

## Needs

`ffmpeg` and Python 3 with `numpy`, `opencv-python` and `Pillow`.

Footage belongs to its creators. Credit them in every post.
