# Surgical 4s Shot Repair & 0-Credit Cinema L-Cut Playbook

When one beat inside an `18s` AI video breaks (clipping through a table, locking the wrong character outside, or revealing the hero bottle too early), **never re-roll the full `18s` clip (`288 credits`)**. Isolate the exact boundary with `ffmpeg`, and fix only that beat.

---

## 1. Detect Exact Visual Cuts & Audio Silence Boundaries

Before cutting or replacing any shot, find frame-exact cuts AND quiet audio valleys so splices are completely click-free:

```bash
# Detect hard visual cuts inside a window (start at e.g. 8.0s)
ffmpeg -ss 8.0 -to 13.0 -i scene03_raw.mp4 \
  -vf "select='gt(scene,0.20)',showinfo" -f null NUL 2>&1 | grep pts_time

# Detect natural audio silences for click-free splicing
ffmpeg -i scene03_raw.mp4 \
  -af "silencedetect=noise=-30dB:d=0.22" -f null NUL 2>&1 | grep silence_
```

> Remember: `pts_time` from `-ss 8.0` is **relative** to `8.0`! Add `8.0` to get the true clip timestamp.

---

## 2. 4-Second Surgical Replacement (`64 cr` vs `288 cr` = **78% Saved**)

Call `generate_elements` inside the **same Scene session** with `duration: 4`, `multi_shots: false`, `sound_enabled: true`, attaching only the DNAs visible in that shot.

### Recipe A · Fixing Table / Furniture Clipping (e.g., Scene 03 Shot 2)
- **Root cause**: Wide/medium framing asks an actor to walk toward a door across a busy steel table.
- **Prompt lock**: Frame **waist-up near the open doorway with zero desk/furniture in frame**. State exact camera axis and forbid clipping.

### Recipe B · Fixing "Locked Wrong Person Outside" Spatial Logic (e.g., Scene 03 Shot 3)
- **Root cause**: Prompt says "Zhang slams the door after Xiao Wang leaves", so the model has *both* Xiao Wang and Aqiang walk out frame-left before the door shuts.
- **Prompt lock**:
  1. Split into micro-beats (`0:00–0:00.7`, `0:00.7–0:02.3`, `0:02.3–0:04.0`).
  2. Explicitly separate trajectories: *"`@xiao_wang` exits OUT through the door on screen-left completely; `@aqiang` clutching `@hairy_phone` takes a hesitant step toward the door; `@zhang_bald` lunges between `@aqiang` and the open doorway, herds `@aqiang` two steps BACK INSIDE toward screen-right against the wall."*
  3. Repeat hard positive lock: *"`@aqiang` stays 100% VISIBLE INSIDE the room to the right of the closed door the entire time."*
  4. Zero dialogue (`No speech. No dialogue. No voices.`) so SFX (door slam + deadbolt clack + Venetian blinds rattle) cuts seamlessly into Shot 4.

### Splice Command
`assemble_comedy_ad.py` automatically joins `[raw part 1] + [shot2_fix] + [shot3_fix] + [raw part 4]` with **`0.03s` triangular `acrossfade`** at every seam.

---

## 3. 0-Credit Cinema L-Cut + Optical-Flow Slow-Mo Push-In (Removing Early Spoilers)

Suppose the model inserted a premature macro shot of your hero product (`14.167s → 16.380s`) right while the actor finishes a punchline (`14.340s → 16.250s`), followed by a shocked reaction (`16.380s → 18.040s`).

- **Why plain cutting fails**: Hard-cutting `14.167–16.380s` chops off the spoken joke.
- **Why `tpad=stop_mode=clone` fails**: Cloning the last frame creates an awkward dead-still freeze tail.
- **The Cinema Solution (`build_lcut_scene()` in `scripts/assemble_comedy_ad.py`)**:
  1. Trim video `0.0 → 14.167s` (muted).
  2. Take the reaction tail `16.380 → 18.040s` (`1.66s`), stretch it smoothly to `~3.0s` via **`setpts=1.82*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`**.
  3. Add a **creeping `7%` comedic shock push-in zoom** using `scale=...:eval=frame` + centered `crop` (avoid `zoompan`, which drops/stutters timestamps!).
  4. Pair with the **continuous unclipped audio** (`0.0–14.167s` + `14.340–16.250s` + `16.950–18.040s`) joined with `0.03s` triangular `acrossfade`.
  - **Result**: Full punchline preserved, zero spoiler, zero frozen frames, *even funnier* dramatic slow-mo eye-widening reaction — **`0 credits`!**
