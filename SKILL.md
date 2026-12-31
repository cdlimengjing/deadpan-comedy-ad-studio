---
name: deadpan-comedy-ad-studio
description: >-
  End-to-end production workflow for 16:9 deadpan-comedy reversal AI commercial shorts
  (冷幽默反转 AI 喜剧广告短片全流程 Skill): 4-act serious-setup-to-absurd-payoff scripting,
  Kolbo AI Visual DNA cast/location/prop locking (including multi-state glow-up character edits),
  native Mandarin dialogue generation with `happy-wan-elements`, 4-second surgical shot repair
  for clipping/spatial-logic bugs (saving ~78% credits), 0-credit Cinema L-cut spoiler removal
  with optical-flow slow-mo push-in, audio-verified dynamic-offset bilingual ZH/EN subtitles
  (burned-in ASS + switchable `mov_text` soft-sub), understated live-footage comedic end-tags,
  and 2s pure-black attribution outros. Use when users ask to make a funny AI product ad,
  reversal short commercial, Kolbo multi-scene comedy skit, or 《梦境牌·奇迹生发液》-style film.
---

# Deadpan Comedy Ad Studio · 冷幽默反转 AI 喜剧广告短片全流程 Skill

Distilled from the real 75-second `16:9` `720p` production **《梦境牌 · 奇迹生发液》** (`1,384 credits` total on Kolbo AI, `0 credits` local assembly/subtitles/packaging). Built so **any AI agent** can consistently ship cinema-grade deadpan-comedy brand shorts without face drift, table clipping, spatial logic bugs, early spoilers, wrong subtitles, or cheesy black-card ads.

---

## Mandatory Guardrails (Always Enforce)

1. **Serious Setup First**: Keep the opening acts grounded, tense, and straight-faced. Never telegraph the joke with goofy music or cartoonish acting in Act I–II.
2. **Confirm Credit Cost Before Paid Calls**: Present the live credit quote (`✦ N credits`) before every Kolbo generation; report actual `credits_used`, never estimate remaining balance arithmetically.
3. **Visual DNA `@ExactName` Binding**: Every `visual_dna_ids` entry MUST appear verbatim in the prompt as `@ExactStoredName` (never "the left man" or possessives).
4. **One Session per Plan Bucket**: Group assets into `Cast & Locations`, `Props`, and `Scene NN — <slug>` (retakes stay in the same scene session). Never re-fire timed-out jobs — always reconcile via `get_generation_status(wait=true)`.
5. **No AI Background Music by Default**: Always lock `No music. No musical score.` in video prompts so post-production controls tension, silence gaps, meme stings, and dialogue ducking cleanly.
6. **Audio-First Verbatim Subtitles**: NEVER build subtitles from draft script text. Always verify against the actual rendered audio track (`silencedetect` + listening/transcription) before burning or muxing.
7. **Attribution Iron Law**: Whenever **kolbo.ai** participates in generating assets, keep the minimalist `Created with kolbo.ai` attribution on the outro card (and include `@kolbo.ai` on Instagram / `kolbo.ai` in YouTube descriptions).

---

## 6-Step Production Workflow

### Step 1 · Align Brief & Draft the 4-Act Deadpan Script
Read [four-act-comedy-script-formula.md](./references/four-act-comedy-script-formula.md).
- Lock **brand/IP name**, **product absurd premise**, **aspect ratio (`16:9`)**, **resolution (`720p` sweet spot)**, and **duration (`4 × 18s ≈ 75s`)**.
- Structure the 4 acts: **Serious Interrogation / Audit → Escalating Absurd Evidence → High-Tension Reversal (add-friend / link demand, NO explicit WeChat/QR terms) → Sunlit Glow-Up Easter Egg**.
- Confirm the user's preferred **ending style** (recommended for comedy: subtle bottom-right live-footage end-tag + `2s` pure-black watermark card, NO separate bottle-ad screen).

### Step 2 · Build & Lock Visual DNA Libraries (`Cast`, `Locations`, `Props`)
Read [kolbo-dna-and-elements-sop.md](./references/kolbo-dna-and-elements-sop.md).
- Generate **clean character sheets**, **empty environment plates** (zero people!), and **exact localized product label props** (e.g., Simplified Chinese gold-foil text rendered cleanly on the hero bottle).
- For before/after comedic transformations, derive State B from State A via image edit (`zhang_bald` → `zhang_hair_v2` preserving exact facial bone structure & uniform).
- Register and link every approved still as a Kolbo Visual DNA before filming.

### Step 3 · Generate 4 Dialogue Scenes on `happy-wan-elements`
- Use the **Locked Intro** Elements prompt contract (`Total: Xs / N shots / AR`, `[GLOBAL LOOK]`, `[CAST]`, `[LOCATION]`, `[LOCATION MAP]`, `[CONTINUITY]`, `[PHYSICS]`, timed `SHOT N`).
- Explicitly state **`No music. No musical score.`** in every shot and lock spatial geography (which side of the table/door each actor stays on).
- Batch independent scenes in parallel; if MCP times out at ~3 minutes while rendering, call `get_generation_status(generation_ids=[...], wait=true)` — **never re-fire**.

### Step 4 · Inspect Every Raw Clip & Run Surgical Repairs / L-cuts
Read [surgical-repair-and-lcut-playbook.md](./references/surgical-repair-and-lcut-playbook.md) and [pitfalls-and-qa-gates.md](./references/pitfalls-and-qa-gates.md).
- Inspect every scene at **2 FPS (frames + audio)** before assembling.
- **Anti-clipping / Spatial-logic bug?** Do NOT re-roll the entire `18s` scene (`288 cr`). Use `ffmpeg` scene detection + `silencedetect` to isolate the exact `3–4s` broken beat, generate a single-shot **`4s` surgical replacement (`64 cr`, ~78% cheaper)** inside the same session, and splice with `0.03s` triangular `acrossfade`.
- **Premature product spoiler?** Use a **0-credit Cinema L-cut** in `assemble_comedy_ad.py`: remove the visual spoiler while keeping the full dialogue audio over the actor's reaction shot stretched via `minterpolate` optical-flow slow-mo + `7%` push-in zoom (zero frozen frames!).

### Step 5 · Build Verbatim Bilingual Subtitles, Audio Mix & Packaging (`0 credits`)
Read [bilingual-subtitles-and-audio-ducking.md](./references/bilingual-subtitles-and-audio-ducking.md).
- Copy [project.example.json](./templates/project.example.json) and [subtitles.example.json](./templates/subtitles.example.json) into your project folder.
- Fill `subtitles.json` with **100% audio-verified verbatim cues** anchored to named timeline markers (`s1`, `s2`, `s3`, `s3_p2`, `s3_p4`, `s4`).
- Optional BGM strategy: leave earlier serious/comedy cues dry (`bgm_cues: []` or only Act 4 reveal sting) if the creator prefers self-scoring in ChatCut / Premiere / Jianying, or supply licensed/temp cues with automatic `sidechaincompress` dialogue ducking.
- Run the portable zero-credit assembler:
  ```bash
  python scripts/assemble_comedy_ad.py --manifest project.json
  ```
  Outputs all 3 deliverables automatically:
  1. `outputs/<prefix>_packaged_720p.mp4` (hard-burned cinema bilingual ASS + top-right watermark + subtle end-tag + `2s` black-screen `Created with kolbo.ai` outro)
  2. `outputs/<prefix>_clean_softsub_720p.mp4` (clean master + switchable `chi`/`eng` `mov_text` soft subtitles)
  3. `outputs/<prefix>_clean_720p.mp4` (pure clean master for further NLE editing)

### Step 6 · Pass All 4 Pre-Delivery QA Gates & Clean Up
1. **Physics & Blocking**: Zero clipping through desks/doors; door-side geography matches cut-to-cut.
2. **Anti-Spoiler & Zero Freeze**: No early product reveal; no dead-still cloned-frame tails.
3. **Verbatim Subtitles**: Extract a 6-frame contact sheet (`verify_subs.png`) + listen to Act I and Act IV to confirm exact word-for-word sync, single-line EN rendering, crisp outline on bright highlights, and zero collision with the bottom-right end-tag.
4. **Audio Levels & Attribution**: Confirm `ffprobe` streams + `volumedetect` (`max_volume ≤ -0.5 dB`) and verify `Created with kolbo.ai` appears cleanly on the `2s` black-screen outro.
5. Delete temporary audition tracks, test renders, and verification PNGs; keep only approved assets, final masters, subtitle tracks, scripts, and `.kolbo/production.md`.

---

## Included Tools & Guides

| File | Purpose |
| :--- | :--- |
| [scripts/assemble_comedy_ad.py](./scripts/assemble_comedy_ad.py) | Manifest-driven 0-credit FFmpeg/Pillow assembler (L-cut, optical-flow slow-mo, surgical splice, end-tag, BGM ducking, subtitles) |
| [scripts/build_subtitles.py](./scripts/build_subtitles.py) | Dynamic-offset bilingual ZH/EN SRT + cinema ASS builder |
| [scripts/package_video.py](./scripts/package_video.py) | Cross-platform pure-text top-right watermark + `2s` black-screen attribution outro (plus optional `--classic-ad-outro`) |
| [templates/project.example.json](./templates/project.example.json) | Complete manifest schema derived from *Dream Brand · Miracle Hair-Growth Serum* |
| [templates/subtitles.example.json](./templates/subtitles.example.json) | Complete 18-cue anchor-relative bilingual subtitle schema |
| [references/four-act-comedy-script-formula.md](./references/four-act-comedy-script-formula.md) | 4-act deadpan comedy formula, compliance rules, and live-footage end-tag design |
| [references/kolbo-dna-and-elements-sop.md](./references/kolbo-dna-and-elements-sop.md) | Visual DNA setup, multi-state edits, Locked Intro prompt template, proxy & timeout fixes |
| [references/surgical-repair-and-lcut-playbook.md](./references/surgical-repair-and-lcut-playbook.md) | 4s surgical splice SOP, anti-clipping/door-logic prompts, 0-credit L-cut + slow-mo push-in |
| [references/bilingual-subtitles-and-audio-ducking.md](./references/bilingual-subtitles-and-audio-ducking.md) | Audio-first verbatim subs, ASS title-safe specs, Windows `libass` fix, soft-sub muxing & ducking |
| [references/pitfalls-and-qa-gates.md](./references/pitfalls-and-qa-gates.md) | All 10 real production failures we solved + 4 hard QA gates |
