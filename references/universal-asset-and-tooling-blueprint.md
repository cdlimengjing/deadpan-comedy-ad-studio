# Universal Asset Checklist, 6 Industry Blueprints & Tool-Agnostic Matrix

This guide lets **any AI agent** instantly map a brand-new product brief into concrete assets, prompts, and interchangeable tools—with zero guesswork.

---

## 1. Universal 10-Asset Pre-Production Slot Spec

Prepare and visually verify all **10 visual slots** before generating a single second of video:

| # | Slot Token | Aspect / Res | Framing & Content Rules | Negative Rules |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `@CHAR_A_BEFORE` | `16:9` / `2K` | Multi-angle character sheet (front, 3/4, profile, close-up) of the authority figure **with the relatable flaw** (e.g., baldness, dark circles, wrinkled suit, chronic fatigue). Neutral studio grey backdrop. | No props hiding the face, no random text, no glam lighting. |
| 2 | `@CHAR_A_AFTER` | `16:9` / `2K` | **Image-edit directly from `@CHAR_A_BEFORE`**. Same bone structure, nose, eyebrows, and wardrobe; **only** transform the flaw into an exaggerated commercial-grade glow-up. | Never generate from scratch via T2I—causes instant "different actor" break. |
| 3 | `@CHAR_B_FOIL` | `16:9` / `2K` | Multi-angle sheet of the earnest straight-man sidekick / assistant / rookie who serves as audience proxy. | Distinct silhouette & age contrast from `@CHAR_A`. |
| 4 | `@CHAR_C_CATALYST` | `16:9` / `2K` | Multi-angle sheet of the ordinary innocent bystander / suspect / customer who casually possesses the hero product's absurd side-effect. | Keep wardrobe grounded and everyday. |
| 5 | `@LOC_PRESSURE` | `16:9` / `2K` | **Empty interior plate** for Acts I–III (cold teal/blue/slate, high-contrast directional overhead light, clear doorway + window + desk geography). | **STRICTLY zero people**, zero legible brand logos, zero posters. |
| 6 | `@LOC_PAYOFF` | `16:9` / `2K` | **Empty interior plate** for Act IV (warm golden-hour sunlight, blinds or tall windows casting volumetric rays, clean background). | **STRICTLY zero people**, distinct mood shift vs `@LOC_PRESSURE`. |
| 7 | `@PROP_HERO_PRODUCT` | `16:9` / `2K` | Clean commercial hero shot of the product bottle/box/gadget with **exact target-language brand & product name**. Inspect every single glyph! | Zero typos, zero distorted labels, zero extra hands. |
| 8 | `@PROP_ABSURD_1` | `16:9` / `2K` | First exaggerated side-effect prop discovered in Act II (ordinary everyday item comically transformed by the product). | Keep lighting grounded & photoreal—never cartoonish CGI. |
| 9 | `@PROP_ABSURD_2` | `16:9` / `2K` | Second bigger escalation prop in Act II (raises the comedic absurd stakes!). | Distinct shape/silhouette from `@PROP_ABSURD_1`. |
| 10 | `@PROP_EASTER_EGG` | `16:9` / `2K` | Subtle everyday desk item transformed by the *same* side-effect, revealed casually in `@CHAR_A_AFTER`'s hand in Act IV. | Instant visual callback connecting Act IV back to Act II. |

---

## 2. Six Cross-Industry Deadpan Comedy Blueprints

Pick the closest industry below and drop its slots directly into the 4-act formula:

| Category | Serious Setup (`LOC_PRESSURE`) | `@CHAR_A_BEFORE → AFTER` | Escalating Absurd Props (`1` / `2` / `EGG`) | Act III Petty Reversal Punchline |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hair-Growth Serum** *(Case Study #1)* | Cold police interrogation | Stern bald captain → youthful lush flowing hair | Hairy smartphone / hairy thermos / hairy enamel mug | *"Case closed! Add me and send the link—then you can leave!"* |
| **2. Anti-Dark-Circle Eye Cream** | Hospital ER quarantine | Panda-eyed sleepless chief surgeon → glowing rested movie-star face | Panda plushie with glowing human eyes / dark espresso cup with bright white halo / surgical lamp blindingly radiant | *"You're discharged. Now drop the link before I lock the ICU!"* |
| **3. Ultra-Strong Stain Remover** | Museum heist vault inspection | Grimy stressed detective in coffee-stained trench → blindingly spotless white coat | Completely erased tattoo on suspect's wrist / blank bleached passport page / invisible spotless coffee mug | *"Alarm was false! Just tell me if it works on noodle grease too!"* |
| **4. Noise-Cancelling Headphones** | Bomb-squad command bunker | Frazzled deafened commander screaming at teammates → serene zen floating calm | Rubber chicken silently mouthing / ringing brass alarm bell with zero sound / silent barking toy dog on desk | *"False alarm! Let me try those before you step out that blast door!"* |
| **5. Super-Hold Styling Gel** | High-stakes wind-tunnel aerospace lab | Windswept messy lead engineer → sculpted razor-sharp immovable pompadour | Steel-hard spiky paintbrush / gale-force leaf bending backwards around a frozen dandelion / indestructible upright pencil | *"Test passed! Forget the turbine—how many pumps did you use?"* |
| **6. Cloud-Soft Pillow / Mattress** | Strict military barracks inspection | Stiff-necked grim drill sergeant → blissfully serene glowing posture | Rock-solid brick wrapped in plush silk / concrete dumbbell drooping like a marshmallow / helmet padded like a croissant | *"Dismissed! Nobody leaves the courtyard until I know the exact filling!"* |

---

## 3. Tool-Agnostic Execution Stack Guide

Choose ANY combination of tools that matches your environment and budget:

### Image Generation & Editing (`10` visual slots)
- **Kolbo AI**: `gpt-image-2.6-flare` (characters/props with text) + `gpt-image-2.6-flare/edit` (`BEFORE → AFTER`) + `mirage-film-2` (empty locations)
- **Google Flow / Gemini**: Nano Banana 2 / 3 (stills + character-consistent edits)
- **Third-Party**: GPT Image 1/2, Midjourney (environments), Flux Kontext (edits), Seedream

### Multi-Shot Dialogue Video (`4 × 18s` or `8–12 × 6–10s`)
- **Native Dialogue + SFX (Recommended — fastest & cheapest)**:
  - Kolbo `happy-wan-elements` (great Mandarin acting, up to 30 ref images, `16 cr/s` at `720p`)
  - Seedance 2.5 / 2.6 (strong staging & action precision; check native language support)
  - Google Flow Veo 3.1 / Omni Flash (strong lip-sync & realism; split into `8s` chained shots)
- **Silent Video Model Fallback** (Kling, Hailuo, Runway, Sora, etc.):
  1. Generate silent video shots locked to your 10 visual refs.
  2. Generate clean speech lines via TTS (ElevenLabs, Edge-TTS, MiniMax, etc.).
  3. Apply lip-sync (`Sync 3`, `LatentSync`, etc.) only on close-up speaking shots.

### Post-Production, Repair & Finishing (`0` credits)
- **Included Scripts** (require only Python `3.10+`, `Pillow`, `ffmpeg`/`ffprobe` with `libass`):
  - `scripts/assemble_comedy_ad.py` — L-cut spoiler removal, `minterpolate` optical-flow slow-mo + `7%` push-in zoom, `0.03s` surgical splice, intertitle card, subtle bottom-right end-tag, `sidechaincompress` BGM ducking, subtitle burn-in & soft-sub muxing.
  - `scripts/build_subtitles.py` — dynamic anchor-relative bilingual SRT + cinema ASS builder.
  - `scripts/package_video.py` — cross-platform pure-text top-right watermark + `2s` pure-black attribution outro.
- **Optional NLE Handoff**: Feed `outputs/<prefix>_clean_<H>p.mp4` into **ChatCut Desktop**, **Jianying (CapCut)**, **Premiere Pro**, or **DaVinci Resolve** for custom licensed BGM, extra sound design, or platform-specific vertical reframing (`9:16`).
