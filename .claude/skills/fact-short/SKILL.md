---
name: fact-short
description: Make a narrated, looping 9:16 YouTube Short / TikTok about a strange fact (history, human body, animals) from one sentence. Fact-checks the claim, writes a looping script, voices it with ElevenLabs (Jennica), renders a code-drawn vertical video with the cinematic-skill engine, burns captions and writes an SRT. Use when the user gives a fact or topic and asks for a Short, a fact video, an "older than you think" timeline, or the next batch of fact Shorts.
---

# Fact Short

One fact in, one looping vertical Short out. Built on the
[cinematic-skill](https://github.com/Moh4696/cinematic-skill) engine (pinned, MIT), plus a patch in
`patches/` that fixes vertical captions and Wikimedia downloads.

## Defaults (the user chose these)

- **Voice:** ElevenLabs "Jennica", `voice_id GrGZY9w6IXhm3DAtiPXT`, model `eleven_v4`.
- **Format:** 1080x1920, 20 to 35 seconds, night look, highlighter captions.
- **Loop:** the last line ends on a lead-in ("...remember:") that flows into the first line, the camera
  returns to the title frame, and there are no fades. The first and last frames must match.

## Setup (once per machine or cloud session)

```bash
bash .claude/skills/fact-short/scripts/setup.sh
```

This clones the engine at a pinned commit into `~/.cache/fact-short` (override with `FACT_SHORT_HOME`),
applies the patch and builds a venv. Projects and renders live there, **never in this repo**.

You also need the ElevenLabs plugin, which is installed per session:

```bash
claude plugin marketplace add elevenlabs/plugin
claude plugin install elevenlabs@elevenlabs
claude mcp login --no-browser plugin:elevenlabs:elevenlabs
```

The login needs a terminal. In a cloud session, run it under `script -qfc ...` with a fifo on stdin, give
the user the URL, and write the `http://localhost:.../callback?code=...` address they paste back into the
fifo. Then the user runs `/reload-plugins`.

## Workflow

1. **Fact-check.**
   - Every claim needs a source. Put the sources in `fact_notes` in `script.json`.
   - Hedge where the science hedges (for example "shark-like fish", "about", "c.").
   - Refuse popular myths, such as the 60%-banana DNA claim or "blood vessels wrap the Earth".
   - Before narrating any span between BC and AD dates, remember there is no year zero.
2. **Project:** `bash scripts/new.sh <name> [timeline|wombat|cleopatra|mammoth|guillotine|oxford|mkultra|moon]`.
   - `timeline` (the sharks template) is a vertical scale-accurate timeline with cards, bars and counters.
   - `wombat` is a free layout: a counting grid, a measured object, a stack and cards.
3. **Script.**
   - Edit `script.json`: one take `T01_all`, 5 to 7 lines, about 60 to 80 words.
   - Write numbers out as words in `spoken`.
   - Line 1 is the hook. The last line is the loop lead-in.
   - Run the engine's `make_beats.py --project <p>` and show the user the beat table. Wait for approval.
4. **Voice.**
   - Call `account_get_usage` and check the credits left (the free plan has 10,000 characters a month).
   - Call `creative_generate_speech` with the joined `spoken` text, Jennica, `eleven_v4`, and one `flow_id`
     reused across the batch.
   - Poll `creative_get_flow_run_status`. Download take 1's `url`, then run
     `ffmpeg -i vo.mp3 -ar 48000 -ac 1 audio/takes/T01_all.wav`.
   - Save that take's `words` array to `words.json`, then run `scripts/overrides_from_words.py <p> words.json`.
     This gives exact line cuts.
5. **Scene.** Adapt `scene.py`, timing each hit with `W(line, "spoken word")`. Then run
   `bash scripts/build.sh <p> probe` and **look at** `out/contact.png`. Fix anything below before rendering.
6. **Final.** Run `bash scripts/build.sh <p> final`. Send the user `out/final_720.mp4` and keep
   `out/final.mp4` and `out/captions.srt` for upload.

## Layout rules (each one broke in a real render)

- **Loop.** Title items use `t_in=-1.0`, and `film.fade_in = film.fade_out = 0`. The first and last
  camera keys must be identical. Nothing except the title may be visible in the title frame, which spans
  about ±4000 world units vertically at zoom 0.85.
- **Cards.**
  - Use cards of 3100x1850, with `title_size` 460 and `body_size` about 210.
  - Keep titles to 10 characters or fewer ("WRANGEL", not "WRANGEL ISLAND"), and body lines short.
  - Text that overflows is clipped silently.
- **Width.** Big title words must stay at or under about 3,600 world units wide (Bebas at about
  0.37 × size × letters). Shrink the size before cutting a word.
- **Timing.** Show a card when its line starts (`L(n) + 0.1`), not on a late word, or the camera arrives
  at an empty board.
- **Captions.** Captions use the patched vertical mode: three words, about 95 px, at 74% of the height,
  above the Shorts UI. Keep big numbers out of the band between 66% and 80% of the frame height.
- **Counters.** A counter needs space between cards. A bar's rounded end cap is large (width 260), so
  keep counters away from bar ends.
- **Images.** The engine draws everything in code. Wikimedia Commons often rate-limits cloud IPs (429).
  Prefer topics that work with cards, numbers, bars and maps, or use the user's own images.

## Budget and rights

- Each Short costs about 400 to 500 ElevenLabs characters per take, and the default is two takes.
- The free plan needs attribution and bars commercial use, so tell the user before anything goes on a
  monetised channel.
- Captions in `out/captions.srt` can also be uploaded to YouTube as a subtitle track.

## Topic backlog

**History:**
Harvard is older than calculus; Nintendo was founded in 1889; Russia and the US are 3.8 km apart; the
Emu War.

**Human:** you are about 1 cm taller in the morning; babies have about 300 bones; humans glow faintly;
your stomach lining renews every few days.

**Animals:** a Greenland shark may predate the USA; octopuses have three hearts and blue blood;
tardigrades have survived space; a mantis shrimp's punch boils water.

**Done:** Cleopatra and the iPhone, sharks and trees, mammoths and pyramids, wombat cubes, guillotine and Star Wars, Oxford and the Aztecs, MKUltra was real, mirrors on the Moon.
