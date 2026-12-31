# Production Pitfalls & 4 Hard QA Gates

All 10 real defects caught and solved during **《梦境牌 · 奇迹生发液》**, preserved so future projects avoid repeating them.

## Real Post-Mortem Table

| # | Defect Encountered | Root Cause | Permanent Fix |
| :--- | :--- | :--- | :--- |
| 1 | `@kolbo/mcp` unreachable / TLS cert error on Windows | Node inside MCP ignored Windows Registry proxy (`127.0.0.1:10808`) | Add `HTTP_PROXY`, `HTTPS_PROXY`, `NODE_USE_ENV_PROXY=1`, `NODE_NO_WARNINGS=1` in `mcp_config.json` |
| 2 | `create_visual_dna` failed without `images` or CDN `fetch failed` | Endpoint requires `images: [...]`; occasional CDN fetch blip | Always pass `images: [...]`; fall back to local disk path on CDN fetch error |
| 3 | `get_generation_status(wait=true)` timed out at 3 min | `18s` Happy Wan video takes 3.5–9 min | Never re-fire! Re-call `get_generation_status(wait=true)` until `all_done: true` |
| 4 | State B glow-up (`@zhang_hair` v1) looked too old | Hair added without rejuvenating skin tone/fatigue | Edit State A explicitly requesting youthful smoother skin while preserving bone structure |
| 5 | Model revealed hero bottle early at `0:32` | Happy Wan inserted unrequested macro prop cut | 0-credit Cinema L-cut removes visual shot while preserving full spoken joke audio |
| 6 | L-cut reaction shot froze dead-still for `1.34s` | Used `tpad=stop_mode=clone` to pad reaction tail | Replaced with `setpts=1.82*PTS` + `minterpolate` (`mci`) + `7%` `eval=frame` push-in zoom |
| 7 | Actor clipped straight through steel interrogation table at `0:40` | Medium-wide prompt sent actor across table to door | 4s surgical repair framed waist-up at doorway with zero furniture in frame (`64 cr`) |
| 8 | Detective locked the *wrong* man outside the room (`0:43–0:46`) | Ambiguous trajectory caused both men to exit frame-left | 4s surgical repair splitting micro-beats and locking `@aqiang` 100% INSIDE frame-right (`64 cr`) |
| 9 | Subtitle lines in Scene 01 didn't match spoken audio | Built cues from script draft instead of raw video audio | Audio-first verbatim verification + dynamic anchor-relative JSON cues |
| 10 | FFmpeg `ass=` filter failed on Windows (`fontsdir=C\:/Windows/Fonts`) | Unescaped colon inside filtergraph parser | Run FFmpeg with `cwd=sub_dir` and pass bare `-vf "ass=file.ass"` |

> Bonus lesson: During rough-cut creative testing, **never stall mid-flow to debate music licensing** — audition temp tracks quickly to nail comedic timing first, then swap/clear final music before public distribution.

---

## 4 Hard Pre-Delivery QA Gates

Never declare a film finished until ALL 4 pass with **real visual & audible evidence**:

1. **Gate 1 · Physics & Spatial Logic**: Inspect every cut seam at `2 FPS`. Confirm zero desk/door clipping, consistent left/right screen geography, and matching props across cuts.
2. **Gate 2 · Anti-Spoiler & Zero Freeze**: Confirm the hero product is NOT spoiled early, and no padded shot freezes dead-still (smooth continuous motion throughout).
3. **Gate 3 · Verbatim Subtitles & Safe Zones**: Render a **6-frame contact sheet** covering dark scenes, bright white highlights, long lines, and the final end-tag frame. Confirm zero missing glyphs, zero bottom-bar clipping, zero end-tag overlap, and word-for-word audio sync on Act I & Act IV.
4. **Gate 4 · Audio Loudness & Attribution**: Confirm `ffprobe` streams (`h264` + `aac` 48kHz stereo + optional `chi`/`eng` `mov_text`), `volumedetect` (`max_volume ≤ -0.5 dB`, no harsh clipping), and clean `Created with kolbo.ai` attribution on the `2s` black-screen outro.
