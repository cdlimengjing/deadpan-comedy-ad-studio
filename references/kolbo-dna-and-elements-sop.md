# Kolbo Visual DNA & `happy-wan-elements` Production SOP

## 1. Cost Benchmark (Verified Live Production)

Model: **`happy-wan-elements`** (`16:9`, `720p`, native Mandarin dialogue & SFX — **`16 credits/s`**).

| Bucket | Model | Unit Cost | Real Production Spend (`梦境牌·奇迹生发液`) |
| :--- | :--- | :--- | :--- |
| Cast sheets (4 DNAs; 1 v1 discarded) | `gpt-image-2.6-flare` / `edit` | `10 cr` / `14 cr` | `58 cr` |
| Empty locations (2 DNAs) | `mirage-film-2` | `3 cr` | `6 cr` |
| Product & gag props (4 DNAs) | `gpt-image-2.6-flare` | `10 cr` | `40 cr` |
| 4 main scenes (`18s` each) | `happy-wan-elements` (`720p`) | `288 cr` / scene | `1,152 cr` |
| 2 surgical shot repairs (`4s` each) | `happy-wan-elements` (`720p`) | `64 cr` / shot | `128 cr` |
| Assembly, L-cut, subs, packaging | Local FFmpeg + Pillow | `0 cr` | **`0 cr`** |
| **Total** | | | **`1,384 credits`** |

> **Why `720p`?** Crisp for social/short-film delivery while cutting video generation cost dramatically vs `1080p`. Always quote live `list_models` prices before firing paid calls!

## 2. Visual DNA Setup Rules

1. **One Session per Bucket**:
   - `Cast & Locations` (image session)
   - `Props` (image session)
   - `Scene 01 — ...`, `Scene 02 — ...`, etc. (video sessions — keep retakes/surgical repairs in the **exact same scene session**!)
2. **Environment DNAs MUST Be Empty**: Zero humans inside location stills, or the model will hallucinate extra background clones during filming.
3. **Multi-State Character Derivation (Glow-Up Gag)**:
   - Generate State A (`@zhang_bald`, weathered 48yo bald detective).
   - Generate State B (`@zhang_hair`) via **image edit of State A**, explicitly instructing: *"keep exact facial bone structure, nose, brows, uniform, and posture; rejuvenate skin texture slightly smoother and add thick flowing dark hair"*.
   - Keep only the approved v2 image in the DNA (`update_visual_dna` in place; never delete+recreate).
4. **Hero Product Label Fidelity**:
   - Generate product bottles at `2K` on `gpt-image-2.6-flare` specifying exact Simplified Chinese characters (`"梦境牌"` / `"奇迹生发液"`). Visually inspect every single glyph before registering the DNA!
5. **`create_visual_dna` Gotcha**:
   - Always pass `images: [url_or_local_path]` (passing only `character_sheet_url` fails). If a Kolbo CDN URL hits a transient `fetch failed` inside `create_visual_dna`, pass the downloaded local file path instead.
   - **Never re-upload an existing Kolbo CDN URL** with `upload_media`.

## 3. Elements Prompt Contract (Locked Intro)

Every `happy-wan-elements` call MUST use `enhance_prompt: false`, `sound_enabled: true`, and this exact structure:

```text
N connected cinematic shots, Xs total, 16:9, Multishot ON
Total: Xs / N shots / 16:9

[GLOBAL LOOK – LOCKED, APPLIES TO EVERY SHOT]
35mm cinema camera, 35mm spherical lens, f/2.8, subtle film grain, <grade>.
<lighting>. No music. No musical score. No subtitles. No on-screen text.

[CAST – IDENTICAL IN EVERY SHOT]
@ExactDNA1: age, build, hair, wardrobe, emotional baseline.
@ExactDNA2: ...
PROP: @ExactPropDNA — brief physical description + who holds it.

[LOCATION]
@ExactLocationDNA: room dimensions, materials, light direction, distances.

[LOCATION MAP]
Screen-left: ... | Center: ... | Screen-right: ...

[CONTINUITY – LOCKED ACROSS EVERY CUT]
Camera side of line, eyelines, hand/prop states, zero teleport, zero clipping.

[PHYSICS]
Weight into floor/furniture, realistic door/cord/cloth/hair physics.

SHOT 1 — 0:00–0:04 — <size / camera move>
<physical verbs, timed acting, quoted Mandarin dialogue>
AUDIO: No music. No musical score. <exact SFX + room tone>.

Total: Xs / N shots / 16:9
POSITIVE LOCKS: <2–3 sentences locking positions, props, zero music, zero subtitles>
```

> **Critical rule**: Every ID in `visual_dna_ids` MUST appear as `@ExactStoredName` in `[CAST]`/`[LOCATION]` AND in every shot where it appears. Never substitute "the suspect" or "the left man".

## 4. Windows `@kolbo/mcp` Proxy & Timeout Recovery

- **Proxy fix (when behind a local Windows proxy like `127.0.0.1:10808`)**: Node inside `@kolbo/mcp` ignores Windows Registry proxy settings. Add `env` inside `~/.gemini/config/mcp_config.json`:
  ```json
  "env": {
    "HTTP_PROXY": "http://127.0.0.1:10808",
    "HTTPS_PROXY": "http://127.0.0.1:10808",
    "NODE_USE_ENV_PROXY": "1",
    "NODE_NO_WARNINGS": "1"
  }
  ```
- **3-Minute MCP Timeout Handling**: Happy Wan `18s` clips take ~3.5–9 minutes, so `get_generation_status(wait=true)` will legitimately hit the 3-minute MCP deadline. **NEVER re-fire `generate_elements`!** Simply call `get_generation_status(generation_ids=[...], wait=true)` again until `all_done: true` and `urls` is non-empty.
