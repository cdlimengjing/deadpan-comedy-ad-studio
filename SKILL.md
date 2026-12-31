---
name: deadpan-comedy-ad-studio
description: >-
  Universal, product-agnostic, tool-agnostic production workflow for 16:9 deadpan-comedy reversal
  AI commercial shorts (通用冷幽默反转 AI 喜剧广告短片全流程 Agent Skill). Works with any product/brand
  and any AI image/video stack (Kolbo AI, Google Flow/Veo 3.1, Seedance, Kling, Hailuo, etc.)
  plus 0-cost local FFmpeg/Pillow finishing. Includes the 10-asset pre-production slot checklist,
  6 cross-industry comedy blueprints, tool-agnostic backend matrix, 4-second surgical shot repair,
  0-cost Cinema L-cut with optical-flow slow-mo push-in, audio-verified dynamic-offset bilingual
  subtitles (burned-in ASS + dual `mov_text` soft-sub), understated live-footage end-tags, and
  2s pure-black attribution outros. Reference Case Study #1: 《梦境牌·奇迹生发液》.
---

# Deadpan Comedy Ad Studio · 通用冷幽默反转 AI 喜剧广告短片全流程 Skill

A **product-agnostic, tool-agnostic** blueprint for directing **60–90 second `16:9` deadpan-comedy reversal commercials** using AI image/video models plus local FFmpeg/Pillow post-production.

> **Core Principle**: Comedy hits hardest when **Acts I–II play 100% straight** (thriller / legal-drama / heist / horror gravity) while absurd side-effects escalate in the frame—until a deadpan **Act III reversal** exposes the protagonist's petty desire for the product, capped by an **Act IV glow-up easter egg**.
>
> **Reference Case Study #1**: *Dream Brand · Miracle Hair-Growth Serum* (`74.92s`, `16:9` `720p`) is included purely as a **verified concrete example** in `templates/project.example.json` and `docs/frames/`. Adapt every slot to your own product, characters, and preferred AI stack.

---

## 1. Universal Pre-Production Checklist (What Any AI Needs Before Filming)

Never start generating video before locking all **10 visual asset slots** and confirming your tool stack. Full slot specs and **6 cross-industry blueprints** live in [universal-asset-and-tooling-blueprint.md](./references/universal-asset-and-tooling-blueprint.md).

### A. Required 10 Visual Asset Slots

| Group | Slot Token | Count | Spec & Purpose |
| :--- | :--- | :---: | :--- |
| **Cast** | `@CHAR_A_BEFORE` | 1 | Authority figure **with the relatable flaw** (tired eyes, bald crown, wrinkled clothes, short stature, etc.). Full character turnaround sheet (`2K`, `16:9`, neutral lighting). |
| **Cast** | `@CHAR_A_AFTER` | 1 | **Derived via image-edit of `@CHAR_A_BEFORE`** (never text-to-image from scratch!). Preserves exact facial bone structure & outfit while delivering the exaggerated glow-up for Act IV. |
| **Cast** | `@CHAR_B_FOIL` | 1 | Straight-faced sidekick / junior witness who delivers exposition and reacts with shock in Act IV. |
| **Cast** | `@CHAR_C_CATALYST` | 1 | Innocent outsider who already owns/accidentally spilled `@PROP_HERO_PRODUCT` and treats absurd side-effects as normal. |
| **Locations** | `@LOC_PRESSURE` | 1 | **EMPTY** cold/high-stakes serious room plate (interrogation room, ER, boardroom, vault, exam hall). **Zero people inside.** |
| **Locations** | `@LOC_PAYOFF` | 1 | **EMPTY** warm/golden commercial-lit room plate for Act IV glow-up contrast. **Zero people inside.** |
| **Props** | `@PROP_HERO_PRODUCT` | 1 | Hero product bottle/box/device (`2K`, exact native-language label text visually verified glyph-by-glyph). **Hide until Act III!** |
| **Props** | `@PROP_ABSURD_1` | 1 | First exaggerated side-effect prop (e.g., everyday item affected by the product). |
| **Props** | `@PROP_ABSURD_2` | 1 | Second escalating side-effect prop for Act II. |
| **Props** | `@PROP_EASTER_EGG` | 1 | Same absurd side-effect secretly sitting on `@CHAR_A_AFTER`'s desk in Act IV. |

### B. Required Audio, Subtitle & Packaging Assets

- **Raw Scene Audio**: Clean dialogue + native foley/SFX **with ZERO AI-generated BGM** (keeps post-production ducking, silence gaps, and comedic stings crisp).
- **Optional BGM / Stings**: (1) Serious underscore for Acts I–III, (2) optional reversal sting right at Act III reveal, (3) lush dramatic/commercial sting on Act IV reveal (`loop: false`). Creators may also leave Acts I–III dry to self-score in an NLE.
- **Subtitle Cue File**: Anchor-relative verbatim JSON verified **from rendered audio**, never from draft scripts (`templates/subtitles.generic.json`).
- **Local Dependencies (`0` credits)**: Python `3.10+`, `Pillow`, `ffmpeg` + `ffprobe` (with `libass`).

### C. Tool-Agnostic Backend Matrix

Swap any slot below with the tools available in your environment:

| Pipeline Stage | Option A: Kolbo AI (All-in-One) | Option B: Google Flow / Gemini | Option C: Seedance / Kling / Hailuo | Option D: Local / NLE |
| :--- | :--- | :--- | :--- | :--- |
| **Character / Prop Sheets** | `gpt-image-2.6-flare` (`2K`) | Nano Banana 2 / 3 | Any `2K` T2I with text fidelity | User-supplied photos |
| **Multi-State Edit (`BEFORE → AFTER`)** | `gpt-image-2.6-flare/edit` | Nano Banana Edit | GPT Image Edit / Flux Kontext | Photoshop / ComfyUI |
| **Empty Location Plates** | `mirage-film-2` | Nano Banana (`empty room`) | Any photoreal T2I | Real location stills |
| **Multi-Shot Dialogue Video** | `happy-wan-elements` (native dialogue) | Veo 3.1 / Omni Flash | Seedance 2.5 / Kling / Hailuo (+ TTS/lipsync if silent) | — |
| **4s Surgical Shot Repair** | `happy-wan-elements` (`4s` single shot) | Veo 3.1 single clip | Single-shot I2V/Elements | — |
| **L-Cut, Slow-Mo, Subs, Packaging** | Optional Kolbo Review | — | — | **Included Python + FFmpeg + Pillow scripts** (or ChatCut / Jianying / Premiere / DaVinci) |

---

## 2. Universal 6-Step Execution Workflow

### Step 1 · Align Brief & Pick a 4-Act Blueprint
Read [four-act-comedy-script-formula.md](./references/four-act-comedy-script-formula.md) and [universal-asset-and-tooling-blueprint.md](./references/universal-asset-and-tooling-blueprint.md).
- Lock: **Brand/IP**, **Product & Absurd Side-Effect**, **Target Format (`16:9`, `720p` or `1080p`, `~60–90s`)**, and **Backend Stack**.
- Map all 4 acts (`Act I Serious Accusation` → `Act II Escalating Absurd Evidence` → `Act III Tension Peak & Petty Reversal` → `Intertitle` → `Act IV Sunlit Glow-Up Easter Egg`).
- Keep dialogue **platform-safe** (avoid explicit app/QR solicitation words; use natural fictional phrasing like *"add me and send the link"*).
- Default ending for comedy: **understated bottom-right live-footage end-tag + `2s` pure-black watermark card** (skip loud separate 5s black-gold ad screens unless requested).

### Step 2 · Generate & Lock All 10 Visual Assets
- Create 3 clean asset buckets: `Cast`, `Locations` (empty, zero people), `Props` (verify every printed label character!).
- Derive `@CHAR_A_AFTER` strictly by editing `@CHAR_A_BEFORE` so audiences recognize it is the *same* person transformed.
- *If using Kolbo AI*: Follow [kolbo-dna-and-elements-sop.md](./references/kolbo-dna-and-elements-sop.md) (one session per bucket, `@ExactStoredName` binding, confirm live credit quote before paid calls, never re-upload CDN URLs, recover 3-min timeouts via `get_generation_status(wait=true)`).

### Step 3 · Generate Multi-Shot Scenes (Dry Dialogue, Zero BGM)
- Write each scene using a locked-spec prompt contract (`Total Xs / N shots / AR`, `[GLOBAL LOOK]`, `[CAST]`, `[LOCATION]`, `[LOCATION MAP]`, `[CONTINUITY]`, `[PHYSICS]`, timed `SHOT N`).
- Always include **`No music. No musical score. No subtitles.`** in every shot so raw audio stays clean for post-production.
- If your chosen video backend does not support native dialogue, generate clean voiceover/TTS lines separately and run lip-sync before assembly.

### Step 4 · Inspect Raw Clips, Run Surgical 4s Repairs & L-Cuts
Read [surgical-repair-and-lcut-playbook.md](./references/surgical-repair-and-lcut-playbook.md).
- Inspect **every raw clip** at `2 FPS` (frames + audio) before assembling.
- **Single-beat glitch (clipping, door geography error, wrong hand)?** Never re-roll the whole scene! Detect cut & silence boundaries via `ffmpeg`, regenerate **only that `3–4s` single shot** (saves ~78% credits), and splice with `0.03s` triangular `acrossfade`.
- **Unwanted early product spoiler?** Cut it visually via a **0-cost Cinema L-cut** while keeping full spoken dialogue over the actor's reaction tail stretched with `minterpolate` optical-flow slow-mo + `7%` push-in zoom (zero frozen frames!).

### Step 5 · Verbatim Bilingual Subtitles, Audio Mix & Packaging (`0` Credits)
Read [bilingual-subtitles-and-audio-ducking.md](./references/bilingual-subtitles-and-audio-ducking.md).
- Copy [project.generic.json](./templates/project.generic.json) and [subtitles.generic.json](./templates/subtitles.generic.json) into your working project directory.
- Fill `subtitles.json` **only after listening to the real rendered audio** (never trust draft script wording!). Bind cues to named anchors (`s1`, `s2`, `s3`, `s3_p2`, `s3_p4`, `s4`) so edits never shift timing.
- Run the portable assembler:
  ```bash
  python scripts/assemble_comedy_ad.py --manifest path/to/project.json
  ```
  Produces 3 deliverables automatically:
  1. `*_packaged_<H>p.mp4` — hard-burned cinema bilingual ASS + top-right watermark + subtle end-tag + `2s` black attribution outro
  2. `*_clean_softsub_<H>p.mp4` — clean master + switchable `chi` / `eng` `mov_text` soft subtitles
  3. `*_clean_<H>p.mp4` — pure clean master for optional NLE polish (ChatCut / Premiere / Jianying / DaVinci)

### Step 6 · Pass All 4 Hard QA Gates & Archive
See [pitfalls-and-qa-gates.md](./references/pitfalls-and-qa-gates.md).
1. **Physics & Spatial Logic**: Zero clipping; actor positions match across cuts (e.g., nobody accidentally locked outside).
2. **Anti-Spoiler & Zero Freeze**: Product stays hidden until Act III; no dead-still cloned-frame tails.
3. **Verbatim Subtitles & Safe Zones**: Render a 6-frame contact sheet covering dark shots, bright highlights, and the final end-tag frame; verify zero missing glyphs, zero line collision, and word-for-word audio sync.
4. **Audio Levels & Attribution**: Confirm `ffprobe` streams + `volumedetect` (`max_volume ≤ -0.5 dB`). Retain platform/tool attribution where required (e.g., `Created with kolbo.ai` when Kolbo generated assets; `@kolbo.ai` on IG / `kolbo.ai` on YouTube).
5. Clean up temporary audition tracks, test renders, and verification screenshots before final handoff.

---

## Included Scripts, Templates & Guides

| Resource | Purpose |
| :--- | :--- |
| [scripts/assemble_comedy_ad.py](./scripts/assemble_comedy_ad.py) | Universal manifest-driven FFmpeg/Pillow assembler (`0` credits) |
| [scripts/build_subtitles.py](./scripts/build_subtitles.py) | Dynamic anchor-offset bilingual SRT + cinema ASS generator |
| [scripts/package_video.py](./scripts/package_video.py) | Cross-platform pure-text watermark + `2s` black outro packager |
| [templates/project.generic.json](./templates/project.generic.json) | Blank reusable manifest for any new product/episode |
| [templates/subtitles.generic.json](./templates/subtitles.generic.json) | Blank anchor-relative 4-act bilingual subtitle skeleton |
| [templates/project.example.json](./templates/project.example.json) | Reference Case Study #1 manifest (*Miracle Hair-Growth Serum*) |
| [templates/subtitles.example.json](./templates/subtitles.example.json) | Reference Case Study #1 verbatim 18-cue subtitle set |
| [references/universal-asset-and-tooling-blueprint.md](./references/universal-asset-and-tooling-blueprint.md) | 10-asset slot spec, **6 cross-industry blueprints**, and full backend matrix |
| [references/four-act-comedy-script-formula.md](./references/four-act-comedy-script-formula.md) | Universal 4-act comedic reversal formula & compliance rules |
| [references/kolbo-dna-and-elements-sop.md](./references/kolbo-dna-and-elements-sop.md) | Kolbo AI Visual DNA, Locked Intro contract, proxy & timeout fixes |
| [references/surgical-repair-and-lcut-playbook.md](./references/surgical-repair-and-lcut-playbook.md) | 4s surgical splice SOP & 0-cost Cinema L-cut + optical-flow slow-mo |
| [references/bilingual-subtitles-and-audio-ducking.md](./references/bilingual-subtitles-and-audio-ducking.md) | Audio-first verbatim subs, ASS safe zones, `libass` fix & `sidechaincompress` |
| [references/pitfalls-and-qa-gates.md](./references/pitfalls-and-qa-gates.md) | 10 real post-mortem lessons + 4 hard pre-delivery QA gates |
