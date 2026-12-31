# Four-Act Deadpan Comedy Commercial Script Formula

Why deadpan reversal commercials outperform loud parody ads: **nobody laughs when a commercial begs for laughs.** The punchline lands hard only when the opening acts play completely straight—like a prestige crime drama, medical thriller, or heist film—while the *facts* inside the frame escalate into total absurdity.

## 1. The Universal 4-Act Structure (`4 × 18s ≈ 75s`)

| Act | Duration | Tone & Lighting | Generic Story Beat (Using Universal Slot Tokens) | Why It Works |
| :--- | :--- | :--- | :--- | :--- |
| **Act I · Serious Premise** | `18s` | `@LOC_PRESSURE` (cold, stark directional light) | `@CHAR_A_BEFORE` aggressively interrogates/inspects `@CHAR_C_CATALYST`, refusing to believe an absurdly desirable result is real (*"It MUST be fake!"*) | Establishes 100% straight-faced stakes; grounds `@CHAR_A`'s envy instantly |
| **Act II · Absurd Evidence** | `~17s` | Same `@LOC_PRESSURE` | `@CHAR_A_BEFORE` or `@CHAR_B_FOIL` inspects `@CHAR_C_CATALYST`'s belongings and uncovers `@PROP_ABSURD_1` → `@PROP_ABSURD_2` | Proves product potency visually *without* spoiling `@PROP_HERO_PRODUCT` early |
| **Act III · Menacing Reversal** | `~18.7s` | Tension peak → instant twist | `@CHAR_B_FOIL` clears `@CHAR_C_CATALYST` → `@CHAR_A_BEFORE` blocks `@CHAR_C_CATALYST` **inside**, shuts/locks door, darkens room → pulls out `@PROP_HERO_PRODUCT` + phone: petty purchase demand! | Subverts a thriller "silence the witness" trope into shameless shopping desperation |
| **Intertitle** | `1.4s` | Minimal black-gold card | Time jump (`三 天 后 / THREE DAYS LATER`) | Resets pacing for maximum Act IV comedic drop |
| **Act IV · Sunlit Glow-Up Easter Egg** | `18s` | `@LOC_PAYOFF` (warm golden-hour backlight) | `@CHAR_B_FOIL` enters and freezes → `@CHAR_A_AFTER` turns in slow-mo with the exaggerated glow-up, casually holds `@PROP_EASTER_EGG`, drops a 4-word deadpan motto as `@CHAR_B_FOIL` drops folders | Peak visual + musical contrast (`cold thriller` → `golden commercial`) |

*(Concrete example: in Reference Case Study #1 **《梦境牌 · 奇迹生发液》**, `@CHAR_A_BEFORE` is a stern bald detective captain, `@PROP_ABSURD_1/2` are a hairy smartphone and hairy thermos, and `@CHAR_A_AFTER` is the same captain rejuvenated with thick flowing hair sipping from a hairy enamel mug.)*

## 2. Platform-Safe Dialogue Rules

- **Avoid explicit platform / QR-code solicitation terms** (e.g., avoid saying "微信扫码", "加微信", "V信", or specific app names). Replace with universal fictional actions:
  - *"把好友加上，链接发我，才能出门！"* (pure phone-handing gesture, zero QR codes or logos).
- **Avoid polyphonic/ambiguous characters** in AI-performed speech; keep shouted lines crisp and under 14–16 syllables per breath.
- **Anti-Spoiler Rule**: Never reveal `@PROP_HERO_PRODUCT` in Act I or Act II. If the generator inserts an unrequested macro bottle shot early, remove it via a **0-cost Cinema L-cut** in post-production instead of re-rolling.

## 3. Comedy Ending Design: Subtle Live-Footage End-Tag > Loud Black Ad Card

Slamming into a flashy 5-second black-gold product card after the punchline signals *"fake corporate ad"* and breaks the deadpan spell.

**Recommended universal ending:**
1. **No separate product macro shot** at the end.
2. **Subtle bottom-right live-footage end-tag** fading in during `@CHAR_A_AFTER`'s final deadpan line (`13.8s → 17.6s` of Act IV):
   - Pure minimalist text with soft drop shadow (ZERO box, border, or glow):
     - Line 1: `<Brand> · <Product>` (`~21px` @ 720p, warm white `80%` opacity)
     - Line 2: `<Deadpan Tagline>` (`~13px` @ 720p, soft ivory `62%` opacity)
   - Place at `right: 4.2%`, `bottom: 6.8%` — clears faces, props, AND centered bilingual subtitles!
3. **`2.0s` pure black-screen watermark/attribution outro** (`0.4s` fade from live action):
   - Centered `@Tool&YourIP` + `Created with <tool>` (e.g., `Created with kolbo.ai`).
   - Do NOT duplicate the top-right watermark on the black outro.

## 4. Series-Ready Brand Naming Pattern

Unify every episode under one fictional series brand prefix so each new short compounds creator IP equity:
- `<Brand> · Miracle Hair-Growth Serum` (crime interrogation → lush hair glow-up)
- `<Brand> · Zero-Shadow Eye Cream` (ER quarantine → movie-star rested face)
- `<Brand> · Total-Erase Stain Spray` (museum vault → spotless blinding white coat)
