<div align="center">

<img src="docs/banner.jpg" width="100%" alt="deadpan-comedy-ad-studio · End-to-End Deadpan Comedy AI Commercial Skill">

# deadpan-comedy-ad-studio

**Turn a straight-faced dramatic premise into a razor-sharp AI comedy commercial.**

Distilled from a real 75-second production (*Dream Brand · Miracle Hair-Growth Serum*, **Kolbo AI `happy-wan-elements` + 0-credit local FFmpeg/Pillow post-production**).<br>
Covers the full pipeline: **4-act deadpan script → Visual DNA cast/location/prop locking → 4s surgical shot repairs → 0-credit Cinema L-cut & optical-flow slow-mo push-in → audio-verified bilingual ZH/EN subtitles → understated live-footage end-tag & 2s pure-black attribution outro.**

![Agent Skill](https://img.shields.io/badge/Agent-Skill-c9a35a?style=for-the-badge)
&nbsp;
![Version](https://img.shields.io/badge/Version-1.0.0-2b2b2b?style=for-the-badge)
&nbsp;
![Real Spend](https://img.shields.io/badge/Benchmark-1%2C384%20credits-4a5a63?style=for-the-badge)
&nbsp;
[![MIT](https://img.shields.io/badge/License-MIT-4a7c59?style=for-the-badge)](LICENSE)

[简体中文](README.md) | **English**

</div>

---

## Real Production Gallery · *Dream Brand · Miracle Hair-Growth Serum*

All frames come directly from the finished `74.92s` `1280×720` film (`Created with kolbo.ai`).

<p align="center">
  <a href="docs/frames/01_interrogation.jpg"><img width="49%" src="docs/frames/01_interrogation.jpg" alt="00:03 Deadpan interrogation opening with verbatim bilingual subs"></a>
  <a href="docs/frames/02_hairy_phone.jpg"><img width="49%" src="docs/frames/02_hairy_phone.jpg" alt="00:27 Absurd hairy phone evidence prop"></a>
  <br><sub>00:03 · ACT I — Straight-faced interrogation &amp; verbatim bilingual subs　/　00:27 · ACT II — Escalating absurd evidence</sub>
</p>

<p align="center">
  <a href="docs/frames/03_door_lock.jpg"><img width="49%" src="docs/frames/03_door_lock.jpg" alt="00:45 4s surgical fix keeping suspect visibly inside"></a>
  <a href="docs/frames/04_add_friend.jpg"><img width="49%" src="docs/frames/04_add_friend.jpg" alt="00:51 Reversal revealing bottle and add-friend demand"></a>
  <br><sub>00:45 · ACT III — 4s surgical repair (suspect stays inside)　/　00:51 · ACT III — Reversal reveal (clean Chinese label)</sub>
</p>

<p align="center">
  <a href="docs/frames/05_glow_up.jpg"><img width="49%" src="docs/frames/05_glow_up.jpg" alt="01:01 Sunlit slow-mo backlit glow-up reveal"></a>
  <a href="docs/frames/06_deadpan_end.jpg"><img width="49%" src="docs/frames/06_deadpan_end.jpg" alt="01:10 Hairy mug and understated bottom-right live-footage end-tag"></a>
  <br><sub>01:01 · ACT IV — Sunlit glow-up easter egg　/　01:10 · Understated live-footage end-tag (zero overlap)</sub>
</p>

---

## Five-Stage Engineering Architecture

<p align="center">
  <img src="docs/architecture.svg" width="100%" alt="deadpan-comedy-ad-studio five-stage pipeline">
</p>

## Why This Workflow Works

- **Play Acts I–II 100% Straight**: Serious thriller framing makes the petty product punchline hit exponentially harder.
- **Save ~78% on Retakes**: Fix single clipping or door-geography bugs with a **4-second surgical replacement (`64 cr`)** instead of re-rolling an entire `18s` clip (`288 cr`).
- **0-Credit Spoiler Removal**: Cut premature product reveals visually via **Cinema L-cut + `minterpolate` optical-flow slow-mo + `7%` push-in zoom**—preserving full spoken punchlines with zero frozen frames.
- **Anchor-Locked Verbatim Subtitles**: Never transcribe from draft scripts. Every cue binds to named scene/splice anchors (`s1`, `s2`, `s3_p2`, `s3_p4`, `s4`) and outputs both burned-in cinema ASS and dual switchable `mov_text` soft subtitles.
- **Comedy-First Ending**: Replace cheesy 5s black-gold ad cards with an understated bottom-right live-footage end-tag + a clean `2s` pure-black `Created with kolbo.ai` outro.

## Quick Start

```bash
git clone https://github.com/cdlimengjing/deadpan-comedy-ad-studio.git .agents/skills/deadpan-comedy-ad-studio

# Requirements: Python 3.10+, pillow, ffmpeg/ffprobe with libass
python scripts/assemble_comedy_ad.py --manifest path/to/project.json
```

See [SKILL.md](SKILL.md) for the 6-step agent workflow and [references/](references/) for deep technical playbooks.

## Notice & License

This repository contains **no raw video files, no copyrighted music/audio, and no credentials**—only original skill documentation, portable Python scripts, JSON templates, and 6 lightweight stills from the creator's own film (*Dream Brand · Miracle Hair-Growth Serum*, created with [kolbo.ai](https://kolbo.ai)).

[MIT License](LICENSE) © 2026 李梦境AIGC (`cdlimengjing`)
