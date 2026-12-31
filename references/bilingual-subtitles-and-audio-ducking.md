# Verbatim Bilingual Subtitles & Audio Ducking Guide

## 1. The Cardinal Rule: Audio-First Verbatim Verification

> **NEVER generate subtitles from your script draft!**
> Video models paraphrase, reorder, or invent sharper phrasing during native speech performance. In our real production, Scene 01's actual audio diverged completely from an earlier draft—catching it only during visual inspection cost a wasted render pass.

**Mandatory workflow:**
1. Assemble the dry clean master (`*_clean_720p.mp4`).
2. Listen to / transcribe **every single scene raw audio file** (`scene01_raw`, `scene02_raw`, `scene03_raw`, `scene03_shot2_fix`, `scene04_raw`) + run `ffmpeg silencedetect`.
3. Record cues relative to **named segment anchors** (`s1`, `s2`, `s3`, `s3_p2`, `s3_p4`, `s4`) inside `subtitles.json` — NOT absolute timestamps! That way, trimming or swapping a shot never shifts downstream subtitles.

## 2. Cinema Bilingual ASS Typesetting (`1280×720`)

Defaults built into `scripts/build_subtitles.py`:

| Style | Font | Size | Color | Outline / Shadow | MarginV | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ZH` | `Microsoft YaHei` | `30px` | `#FFFFFF` | `2.3` / `1.7` (`&H10000000` / `&H90000000`) | `56px` | Crisp, zero background box, readable over bright paper/mugs |
| `EN` | `Segoe UI` | `20px` | `#EEF2F6` | `2.0` / `1.5` (`&H10000000` / `&H90000000`) | `26px` | Lifted cleanly off bottom player scrub-bar; single-line |

- **Collision safety with bottom-right end-tag**: Keep final cue (`要相信奇迹。` / `Believe in miracles.`) centered and concise so it keeps `>220px` horizontal clearance from the bottom-right end-tag (`right: 4.2%`, `bottom: 6.8%`).
- **Windows FFmpeg `libass` escaping trap**: Never pass `fontsdir=C\:/Windows/Fonts` inside Python strings — unescaped colons break FFmpeg's filtergraph parser (`No option name near '/Windows/Fonts'`). Instead, run FFmpeg with `cwd=str(sub_dir)` and pass bare **`-vf "ass=film_bilingual.ass"`**!
- **Dual Switchable Soft Subtitles**: `assemble_comedy_ad.py` also muxes `zh.srt` (`language=chi`, `title=简体中文`) and `en.srt` (`language=eng`, `title=English`) as `mov_text` streams into `*_clean_softsub_720p.mp4` for YouTube / Bilibili / local players.

## 3. Dialogue-Aware Audio Ducking & Self-Scoring Option

- **Always use `sidechaincompress`** driven by the dry dialogue track (`[0:a]`) so BGM automatically dips beneath Mandarin speech and swells cleanly during silent visual gags (e.g., slow-mo hair flip).
- **Normalize quiet source audio first**: Check `ffmpeg -af volumedetect` before mixing! Web-sourced BGM stings often sit at `-34 dB` mean and vanish behind `-24 dB` dialogue unless boosted cleanly (`highpass=f=75,volume=15dB,alimiter=limit=0.90`).
- **Single-play meme stings**: Set `"loop": false` for iconic short stings so they never repeat awkwardly.
- **Peak safety limiter**: Always finish the mix graph with `alimiter=limit=0.95:attack=5:release=50` so `max_volume` stays `≤ -0.5 dB` (zero digital clipping).
- **Creator self-scoring support**: If a director wants to drop in their own copyrighted/custom BGM for Acts I–III in ChatCut, Premiere, or Jianying, omit those cues from `bgm_cues` in `project.json` — `assemble_comedy_ad.py` leaves those segments 100% dry dialogue + native SFX while keeping approved later stings intact, and prints exact anchor timestamps in its JSON summary!
