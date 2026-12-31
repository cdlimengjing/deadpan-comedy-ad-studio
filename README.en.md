<div align="center">

<img src="docs/banner.jpg" width="100%" alt="deadpan-comedy-ad-studio · Universal Deadpan Comedy AI Commercial Skill">

# deadpan-comedy-ad-studio

**A universal, product-agnostic, tool-agnostic Agent Skill for deadpan-comedy reversal AI commercial shorts.**

*Dream Brand · Miracle Hair-Growth Serum* is only **Reference Case Study #1**—this skill packages a **portable production blueprint** so **any AI agent** immediately knows: **which 4-act formula to write, which 10 asset slots to prepare, which AI backends can fill each slot, how to fix glitches for ~78% less, and how to finish cleanly at zero extra cost.**

![Agent Skill](https://img.shields.io/badge/Agent-Skill-c9a35a?style=for-the-badge)
&nbsp;
![Version](https://img.shields.io/badge/Version-1.1.0-2b2b2b?style=for-the-badge)
&nbsp;
![Stacks](https://img.shields.io/badge/Stacks-Kolbo%20·%20Veo%20·%20Seedance%20·%20Kling-4a5a63?style=for-the-badge)
&nbsp;
[![MIT](https://img.shields.io/badge/License-MIT-4a7c59?style=for-the-badge)](LICENSE)

[简体中文](README.md) | **English**

</div>

---

## 10-Slot Universal Asset Checklist

Before generating a single second of video, prepare and verify:
- **4 Cast Slots**: `@CHAR_A_BEFORE` (flawed authority figure), `@CHAR_A_AFTER` (**image-edit** of `BEFORE`—never T2I from scratch!), `@CHAR_B_FOIL` (straight-man sidekick), `@CHAR_C_CATALYST` (innocent owner of the absurd side-effect).
- **2 Empty Location Plates** *(strictly zero people)*: `@LOC_PRESSURE` (cold serious room for Acts I–III) and `@LOC_PAYOFF` (warm sunlit commercial room for Act IV).
- **4 Prop Slots**: `@PROP_HERO_PRODUCT` (exact native-language label verified glyph-by-glyph; **hide until Act III**), `@PROP_ABSURD_1`, `@PROP_ABSURD_2`, and `@PROP_EASTER_EGG` (secret callback in Act IV).
- **Audio**: Dry dialogue + foley (**no AI BGM**) + optional cues for post-production ducking.

## Tool-Agnostic Backend Matrix

| Stage | Kolbo AI | Google Flow / Gemini | Seedance / Kling / Hailuo | Local / NLE |
| :--- | :--- | :--- | :--- | :--- |
| **Character & Prop Sheets** | `gpt-image-2.6-flare` (`2K`) | Nano Banana 2 / 3 | Any `2K` T2I with sharp text | Real product photos |
| **Glow-Up Edit (`BEFORE → AFTER`)** | `gpt-image-2.6-flare/edit` | Nano Banana Edit | GPT Image Edit / Flux Kontext | Photoshop / ComfyUI |
| **Empty Locations** | `mirage-film-2` | Nano Banana (`empty`) | Any photoreal T2I | Real location stills |
| **Multi-Shot Dialogue Video** | `happy-wan-elements` | Veo 3.1 / Omni Flash | Seedance 2.5 / Kling / Hailuo (+ TTS/lipsync) | — |
| **L-Cut, Slow-Mo, Subs & Packaging** | Optional Kolbo Review | — | — | **Included Python + FFmpeg + Pillow** (or ChatCut / Premiere / DaVinci) |

See [references/universal-asset-and-tooling-blueprint.md](references/universal-asset-and-tooling-blueprint.md) for **6 cross-industry blueprints** (Hair Serum, Eye Cream, Stain Remover, Headphones, Styling Gel, Cloud Pillow).

---

## Five-Stage Universal Architecture

<p align="center">
  <img src="docs/architecture.svg" width="100%" alt="deadpan-comedy-ad-studio universal five-stage pipeline">
</p>

## Reference Case Study #1 · *Dream Brand · Miracle Hair-Growth Serum*

Six frames from the finished `74.92s` `1280×720` benchmark film (`1,384 credits` total on [kolbo.ai](https://kolbo.ai), `0 credits` local post-production):

<p align="center">
  <a href="docs/frames/01_interrogation.jpg"><img width="49%" src="docs/frames/01_interrogation.jpg" alt="00:03 Deadpan interrogation opening"></a>
  <a href="docs/frames/02_hairy_phone.jpg"><img width="49%" src="docs/frames/02_hairy_phone.jpg" alt="00:27 Absurd evidence prop"></a>
  <br><sub>00:03 · ACT I (`@LOC_PRESSURE` + `@CHAR_A_BEFORE`)　/　00:27 · ACT II (`@PROP_ABSURD_1`)</sub>
</p>

<p align="center">
  <a href="docs/frames/03_door_lock.jpg"><img width="49%" src="docs/frames/03_door_lock.jpg" alt="00:45 4s surgical repair"></a>
  <a href="docs/frames/04_add_friend.jpg"><img width="49%" src="docs/frames/04_add_friend.jpg" alt="00:51 Reversal product reveal"></a>
  <br><sub>00:45 · ACT III — 4s surgical fix (suspect kept inside)　/　00:51 · ACT III (`@PROP_HERO_PRODUCT`)</sub>
</p>

<p align="center">
  <a href="docs/frames/05_glow_up.jpg"><img width="49%" src="docs/frames/05_glow_up.jpg" alt="01:01 Sunlit glow-up reveal"></a>
  <a href="docs/frames/06_deadpan_end.jpg"><img width="49%" src="docs/frames/06_deadpan_end.jpg" alt="01:10 Easter egg & end-tag"></a>
  <br><sub>01:01 · ACT IV (`@LOC_PAYOFF` + `@CHAR_A_AFTER`)　/　01:10 · ACT IV (`@PROP_EASTER_EGG` + subtle end-tag)</sub>
</p>

## Quick Start

```bash
git clone https://github.com/cdlimengjing/deadpan-comedy-ad-studio.git .agents/skills/deadpan-comedy-ad-studio
cp templates/project.generic.json my_project/project.json
cp templates/subtitles.generic.json my_project/subtitles.generic.json

# Requirements: Python 3.10+, pillow, ffmpeg/ffprobe with libass
python scripts/assemble_comedy_ad.py --manifest my_project/project.json
```

[MIT License](LICENSE) © 2026 李梦境AIGC (`cdlimengjing`)
