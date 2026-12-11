# SMP Cinema (tuff-edits)

## The person

- Writes casual Bulgarian, sometimes in Latin letters. Reply in Bulgarian, short and concrete.
- Always say how many vidIQ credits a step used, and ask before anything expensive. They watch their usage limit.
- Not a programmer. Explain results, not code. Send finished videos as files.

## The project

**SMP Cinema** is a new YouTube and TikTok channel of cinematic "tuff/aura" edits of Minecraft SMP content. It started with Unstable SMP, but is meant for any SMP or community.

- Reference style: TikTok @unstablesmp_hub, and @ghonxmc's 1:18 three-act war edit.
- The person prefers story edits, about 60–90 s: a cold open, then lore with narration, then tension, then the drop with a fast montage.
- Channel email: smpcinema441@gmail.com.
- Channel art and texts are in `tuff-edits/branding/`. The mascot is an original Minecraft-style head (hood, mask, purple glowing eyes), drawn by `tools/brand.py`. Never use Steve or another real character.
- Credit the original creator in every video description: `Footage: <creator> – <link>`.

## Code (`tuff-edits/`)

- `tuff_edit.py RECIPE.json [--preview|--audio-only]` is the engine. It uses ffmpeg, OpenCV, numpy and PIL. Run it from `recipes/`, because paths are relative to the recipe.
  - Picture: beat-synced vertical 1080x1920 edits, speed ramps, shake, RGB split, flashes, LUT grade, pixel-font captions and cards.
  - Sound: synthesized boom, riser and whoosh, music beds, voice ducking with `duck_hold`, a voice noise gate, and `voice_norm: clip`.
  - See `tuff-edits/README.md` for every recipe key.
- `recipes/03_build.py` writes `03_tomb_story.json`, the story edit. `line()` cuts one whole sentence from a voice stem. It finds the cut points from the transcript words plus the stem's loudness, so no word is clipped and no neighbouring word gets in. Sentences are chained with a 0.55 s pause.
- `tools/sources.tsv` lists every source clip (YouTube id and seconds). `tools/fetch_sources.py` downloads them into `work/clips/` with yt-dlp, free.
  - Inside a cloud session use vidIQ `trim_media` instead, which costs 1 credit per clip.
- `tools/vocals.py` (or `vocals.sh`) makes Demucs voice stems in `work/vocals/`. Always use stems for dialogue and narration, never the clip's own audio: the source music would jump at every cut.
- `tools/words2captions.py` turns vidIQ word timings (`recipes/words/*.txt`) into captions. Transcripts can be ~0.4 s off: trust the stem's loudness over them.
- `music/` holds the generated tracks (cannot be generated again identically). Copy them to `work/music/` before rendering.
  - `phonk_a` 173 BPM, drop 14.25 s.
  - `phonk_b` 125 BPM, 808 hit 13.52 s.
  - `requiem` choir, climax ~47 s.
- `work/` and `out/` are gitignored (media).
- TikTok upload version: `ffmpeg -i X.mp4 -c:v libx264 -preset slow -crf 21 -maxrate 6M -bufsize 12M -c:a copy X_tiktok.mp4`, about 60 MB. Keep text out of the bottom ~18%.

## Lessons from the person's feedback

- Cut voice lines as whole sentences with a clear pause after each. They hated clipped words and music that changes at every cut.
- No drone or rumble under silences: it sounds like wind. Use a quiet, muffled music bed instead (bed `lowpass`), and have music from the very first second.
- Check sound by measuring (`--audio-only`, RMS per window), and show before/after comparisons side by side when asked.

## Status and next steps

1. **Done:**
   - edit #1 SPOKE (`01_spoke_army`);
   - edit #2 THE MAFIA (`02_the_mafia`);
   - edit #3 THE TOMB OF THE MAFIA (`03_tomb_story`, 81 s story edit), which the person approved;
   - channel art.
2. **The person is creating the YouTube channel** (SMP Cinema, @smpcinema) with smpcinema441@gmail.com, then a TikTok account with the same name.
3. **Next: connect the new channel to vidIQ**, then make about 10 clips from https://www.youtube.com/watch?v=FZcTjE_PdBU in this style. Quote the credit cost first.
