#!/usr/bin/env python3
"""Manifest-driven, 0-credit FFmpeg/Pillow assembler for deadpan comedy AI commercial shorts.

Supports:
- Normalizing multi-scene AI video clips to a unified resolution / fps / 48kHz stereo format
- Zero-credit Cinema L-cut spoiler removal + optical-flow slow-mo (`minterpolate`) + push-in zoom
- Surgical shot splicing (`0.03s` triangular `acrossfade` at silence boundaries)
- Minimalist cinema intertitle cards (e.g. "三 天 后")
- Understated bottom-right live-footage comedic end-tag overlay with smooth alpha fade
- Flexible multi-cue BGM mixing with `sidechaincompress` dialogue ducking & single-play meme stings
- Dynamic-offset bilingual ZH/EN subtitles (hard-burned ASS on packaged + dual `mov_text` soft-sub on clean)
- Pure-text top-right watermark + 2s pure-black creator/platform attribution outro via `package_video.py`

Deliverables written to `output_dir`:
1. `<prefix>_packaged_<res>.mp4`       (hard-subbed bilingual + watermark + BGM + end-tag + black outro)
2. `<prefix>_clean_softsub_<res>.mp4`  (clean master + switchable dual ZH/EN soft subtitle tracks)
3. `<prefix>_clean_<res>.mp4`          (pure clean master, no subs/watermark/outro)
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import package_video as pkg  # noqa: E402


def probe_duration(path: Path) -> float:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(res.stdout.strip())


def resolve_path(base: Path, raw: str) -> Path:
    p = Path(raw)
    return p if p.is_absolute() else (base / p).resolve()


def normalize_clip(
    src: Path,
    dst: Path,
    width: int = 1280,
    height: int = 720,
    fps: int = 24,
    start: float | None = None,
    end: float | None = None,
    mute: bool = False,
) -> None:
    cmd = ["ffmpeg", "-y"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}"]
    if end is not None:
        cmd += ["-to", f"{end:.3f}"]
    cmd += ["-i", str(src)]
    vf = (
        f"scale={width}:{height}:force_original_aspect_ratio=decrease,"
        f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},format=yuv420p"
    )
    if mute:
        dur = (end - start) if (start is not None and end is not None) else 2.2
        cmd += [
            "-f", "lavfi", "-t", f"{max(0.1, dur):.3f}",
            "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-vf", vf, "-map", "0:v", "-map", "1:a", "-shortest",
        ]
    else:
        cmd += ["-vf", vf, "-af", "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"]
    cmd += [
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(dst),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Normalize failed for {src}:\n{res.stderr}")


def render_intertitle_card(width: int, height: int, text: str, subtext: str, out_path: Path) -> None:
    bg = Image.new("RGB", (width, height))
    px = bg.load()
    aspect = width / max(1, height)
    for y in range(height):
        dy = ((y / max(1, height - 1)) - 0.5) * 2.0
        for x in range(width):
            dx = ((x / max(1, width - 1)) - 0.5) * 2.0 * (aspect / 1.6)
            glow = (max(0.0, 1.0 - min(1.0, math.sqrt(dx * dx + dy * dy) / 1.1))) ** 2.2
            px[x, y] = (int(round(4 + 20 * glow)), int(round(5 + 16 * glow)), int(round(8 + 10 * glow)))

    canvas = bg.convert("RGBA")
    draw = ImageDraw.Draw(canvas)
    title_font = pkg.load_font(pkg.FONT_BOLD_CANDIDATES, max(28, int(round(height * 0.082))))
    sub_font = pkg.load_font(pkg.FONT_MEDIUM_CANDIDATES, max(14, int(round(height * 0.025))))

    cx = width / 2.0
    tracking = max(6, int(round(width * 0.012)))
    widths = [draw.textbbox((0, 0), ch, font=title_font)[2] - draw.textbbox((0, 0), ch, font=title_font)[0] for ch in text]
    x = cx - (sum(widths) + tracking * max(0, len(text) - 1)) / 2.0
    ref_bb = draw.textbbox((0, 0), text, font=title_font)
    ty = height * 0.44 - (ref_bb[1] + ref_bb[3]) / 2.0
    for ch, w in zip(text, widths):
        bb = draw.textbbox((0, 0), ch, font=title_font)
        draw.text((x - bb[0], ty), ch, font=title_font, fill=(248, 242, 230, 255))
        x += w + tracking

    ly = int(round(height * 0.53))
    hl = int(round(width * 0.09))
    for i in range(-hl, hl + 1):
        a = int(round(170 * (1.0 - (abs(i) / hl) ** 1.4)))
        draw.line([(int(cx + i), ly), (int(cx + i), ly + 1)], fill=(228, 190, 118, a))

    if subtext:
        sw = draw.textlength(subtext, font=sub_font)
        draw.text((cx - sw / 2.0, height * 0.565), subtext, font=sub_font, fill=(214, 182, 122, 200))

    canvas.convert("RGB").save(out_path, "PNG")


def build_intertitle_clip(png_path: Path, dst: Path, width: int, height: int, duration: float = 1.4, fps: int = 24) -> None:
    fade_out_st = max(0.0, duration - 0.35)
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-t", f"{duration:.3f}", "-framerate", str(fps), "-i", str(png_path),
        "-f", "lavfi", "-t", f"{duration:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
        "-vf", f"scale={width}:{height},setsar=1,fps={fps},format=yuv420p,"
               f"fade=t=in:st=0:d=0.35:color=black,fade=t=out:st={fade_out_st:.3f}:d=0.35:color=black",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", str(dst),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Intertitle build failed:\n{res.stderr}")


def render_subtle_end_tag(width: int, height: int, title: str, subtitle: str, out_path: Path) -> None:
    """Render an understated bottom-right live-footage comedic end-tag PNG (no box/border/bar)."""
    scale = 2
    cw, ch = width * scale, height * scale
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    title_font = pkg.load_font(pkg.FONT_MEDIUM_CANDIDATES, max(14, int(round(height * 0.029))) * scale)
    sub_font = pkg.load_font(pkg.FONT_MEDIUM_CANDIDATES, max(10, int(round(height * 0.018))) * scale)
    probe = ImageDraw.Draw(canvas)

    def measure(txt: str, font: ImageFont.FreeTypeFont, trk: int) -> tuple[list[int], int, int, int]:
        ws, min_t, max_b = [], 10**6, -10**6
        for ch_i in txt:
            bb = probe.textbbox((0, 0), ch_i, font=font)
            ws.append(bb[2] - bb[0])
            min_t = min(min_t, bb[1])
            max_b = max(max_b, bb[3])
        return ws, sum(ws) + trk * max(0, len(txt) - 1), min_t, max_b - min_t

    trk_t = max(1, int(round(width * 0.0012))) * scale
    trk_s = max(1, int(round(width * 0.0008))) * scale
    t_ws, t_w, t_min, t_h = measure(title, title_font, trk_t)
    s_ws, s_w, s_min, s_h = measure(subtitle, sub_font, trk_s)

    gap = int(round(height * 0.011)) * scale
    right_x = cw - int(round(cw * 0.042))
    s_top = ch - int(round(ch * 0.068)) - s_h
    t_top = s_top - gap - t_h

    def draw_right(layer: Image.Image, txt: str, font, ws, tw, min_t, top_y, trk, fill, dy=0.0):
        d = ImageDraw.Draw(layer)
        x = right_x - tw
        for ch_i, w in zip(txt, ws):
            bb = d.textbbox((0, 0), ch_i, font=font)
            d.text((x - bb[0], top_y - min_t + dy), ch_i, font=font, fill=fill)
            x += w + trk

    sh1 = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw_right(sh1, title, title_font, t_ws, t_w, t_min, t_top, trk_t, (0, 0, 0, 115), dy=1.5 * scale)
    canvas.alpha_composite(sh1.filter(ImageFilter.GaussianBlur(radius=2.0 * scale)))

    sh2 = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw_right(sh2, subtitle, sub_font, s_ws, s_w, s_min, s_top, trk_s, (0, 0, 0, 100), dy=1.2 * scale)
    canvas.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(radius=1.6 * scale)))

    tl = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw_right(tl, title, title_font, t_ws, t_w, t_min, t_top, trk_t, (248, 244, 236, 206))
    draw_right(tl, subtitle, sub_font, s_ws, s_w, s_min, s_top, trk_s, (234, 226, 212, 160))
    canvas.alpha_composite(tl)

    canvas.resize((width, height), Image.Resampling.LANCZOS).save(out_path, "PNG")


def apply_end_tag_overlay(
    src: Path, tag_png: Path, dst: Path,
    fade_in_start: float, fade_in_dur: float,
    fade_out_start: float, fade_out_dur: float, fps: int = 24,
) -> None:
    dur = probe_duration(src)
    fo_st = min(fade_out_start, max(0.0, dur - fade_out_dur))
    cmd = [
        "ffmpeg", "-y", "-i", str(src),
        "-loop", "1", "-t", f"{dur:.3f}", "-framerate", str(fps), "-i", str(tag_png),
        "-filter_complex",
        f"[1:v]format=rgba,fade=t=in:st={fade_in_start:.3f}:d={fade_in_dur:.3f}:alpha=1,"
        f"fade=t=out:st={fo_st:.3f}:d={fade_out_dur:.3f}:alpha=1[tag];"
        f"[0:v][tag]overlay=0:0:shortest=1,format=yuv420p[vout]",
        "-map", "[vout]", "-map", "0:a",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "copy", str(dst),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"End-tag overlay failed:\n{res.stderr}")


def build_lcut_scene(src: Path, dst: Path, lcut: dict, width: int, height: int, fps: int, tmp: Path) -> None:
    """Remove a premature spoiler shot visually while keeping full dialogue via slow-mo push-in."""
    cut_st = float(lcut["cut_start"])
    cut_en = float(lcut["cut_end"])
    slow_factor = float(lcut.get("slow_factor", 1.82))
    zoom_pct = float(lcut.get("zoom_pct", 0.07))
    zoom_dur = float(lcut.get("zoom_dur", 3.0))
    audio_segs: list[list[float]] = lcut["audio_keep_ranges"]

    v1 = tmp / f"{src.stem}_lcut_v1.mp4"
    v2 = tmp / f"{src.stem}_lcut_v2.mp4"
    normalize_clip(src, v1, width, height, fps, start=0.0, end=cut_st, mute=True)
    normalize_clip(src, v2, width, height, fps, start=cut_en, mute=True)

    a_filters = []
    for i, (as_, ae_) in enumerate(audio_segs):
        a_filters.append(f"[2:a]atrim={as_:.3f}:{ae_:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a{i}]")
    prev = "[a0]"
    for i in range(1, len(audio_segs)):
        nxt = f"[a_mix_{i}]" if i < len(audio_segs) - 1 else "[aout]"
        a_filters.append(f"{prev}[a{i}]acrossfade=d=0.03:c1=tri:c2=tri{nxt}")
        prev = nxt

    fc = (
        f"[1:v]setpts={slow_factor:.3f}*PTS,"
        f"minterpolate=fps={fps}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,"
        f"scale=w='trunc({width}*(1+{zoom_pct:.3f}*min(t/{zoom_dur:.2f},1))/2)*2':"
        f"h='trunc({height}*(1+{zoom_pct:.3f}*min(t/{zoom_dur:.2f},1))/2)*2':eval=frame,"
        f"crop={width}:{height}:(iw-{width})/2:(ih-{height})/2,setsar=1,format=yuv420p[v2p];"
        f"[0:v][v2p]concat=n=2:v=1:a=0,format=yuv420p[vout];"
        + ";".join(a_filters)
    )
    cmd = [
        "ffmpeg", "-y", "-i", str(v1), "-i", str(v2), "-i", str(src),
        "-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", str(dst),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"L-cut build failed for {src}:\n{res.stderr}")


def build_spliced_scene(src: Path, dst: Path, splices: list[dict], base_dir: Path, width: int, height: int, fps: int, tmp: Path) -> dict[str, float]:
    """Splice surgical replacement clips into a raw scene with 0.03s click-free acrossfades."""
    parts: list[Path] = []
    part_durations: dict[str, float] = {}
    for idx, sp in enumerate(splices):
        p_out = tmp / f"{src.stem}_sp{idx}.mp4"
        if "file" in sp:
            rep = resolve_path(base_dir, sp["file"])
            if not rep.exists():
                raise FileNotFoundError(f"Missing splice file: {rep}")
            normalize_clip(rep, p_out, width, height, fps, start=sp.get("start"), end=sp.get("end"))
        else:
            normalize_clip(src, p_out, width, height, fps, start=sp.get("start"), end=sp.get("end"))
        parts.append(p_out)
        if sp.get("anchor_name"):
            part_durations[sp["anchor_name"]] = probe_duration(p_out)

    inputs = []
    for p in parts:
        inputs += ["-i", str(p)]
    n = len(parts)
    v_in = "".join(f"[{i}:v]" for i in range(n))
    af = [f"{v_in}concat=n={n}:v=1:a=0,format=yuv420p[vout]"]
    prev = "[0:a]"
    for i in range(1, n):
        nxt = f"[a_sp_{i}]" if i < n - 1 else "[aout]"
        af.append(f"{prev}[{i}:a]acrossfade=d=0.03:c1=tri:c2=tri{nxt}")
        prev = nxt

    cmd = [
        "ffmpeg", "-y", *inputs, "-filter_complex", ";".join(af),
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(dst),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"Splice build failed for {src}:\n{res.stderr}")
    return part_durations


def mix_bgm_cues(dry_video: Path, out_video: Path, cues: list[dict], anchors: dict[str, float], base_dir: Path) -> list[dict]:
    """Mix arbitrary BGM/SFX cues with sidechain dialogue ducking & lossless video copy."""
    active_cues = [c for c in cues if resolve_path(base_dir, c["file"]).exists()]
    if not active_cues:
        out_video.write_bytes(dry_video.read_bytes())
        return []

    total_dur = probe_duration(dry_video)
    cmd = ["ffmpeg", "-y", "-i", str(dry_video)]
    n_duck = sum(1 for c in active_cues if c.get("duck", True))
    sc_splits = "".join(f"[sc{i}]" for i in range(n_duck))
    chains = [f"[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,asplit={1 + n_duck}[dry_mix]{sc_splits}"]
    mix_labels = ["[dry_mix]"]
    report = []
    sc_idx = 0

    for idx, c in enumerate(active_cues, start=1):
        c_path = resolve_path(base_dir, c["file"])
        start_t = float(anchors.get(c.get("anchor", ""), 0.0)) + float(c.get("offset", 0.0))
        start_t = max(0.0, min(total_dur - 0.1, start_t))
        max_dur = max(0.1, total_dur - start_t)
        loop = bool(c.get("loop", False))
        dur = float(c["duration"]) if "duration" in c else (max_dur if loop else min(probe_duration(c_path), max_dur))
        dur = min(dur, max_dur)
        vol = float(c.get("volume", 0.5))
        fi = float(c.get("fade_in", 0.08))
        fo = min(float(c.get("fade_out", 0.8)), dur * 0.4)
        fo_st = max(0.0, dur - fo)
        delay_ms = int(round(start_t * 1000.0))

        if loop:
            cmd += ["-stream_loop", "-1"]
        cmd += ["-i", str(c_path)]

        hp = int(c.get("highpass", 70))
        lp = c.get("lowpass")
        eq = f"highpass=f={hp}" + (f",lowpass=f={int(lp)}" if lp else "")
        chains.append(
            f"[{idx}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"atrim=0:{dur:.3f},asetpts=PTS-STARTPTS,{eq},volume={vol:.3f},"
            f"afade=t=in:st=0:d={fi:.3f},afade=t=out:st={fo_st:.3f}:d={fo:.3f},"
            f"adelay={delay_ms}|{delay_ms}[c{idx}_pre]"
        )
        if c.get("duck", True):
            ratio = float(c.get("duck_ratio", 5.5))
            thr = float(c.get("duck_threshold", 0.02))
            chains.append(f"[c{idx}_pre][sc{sc_idx}]sidechaincompress=threshold={thr}:ratio={ratio}:attack=20:release=320:makeup=1[c{idx}_out]")
            sc_idx += 1
        else:
            chains.append(f"[c{idx}_pre]anull[c{idx}_out]")
        mix_labels.append(f"[c{idx}_out]")
        report.append({"id": c.get("id", c_path.stem), "range": [round(start_t, 3), round(start_t + dur, 3)], "loop": loop})

    chains.append(f"{''.join(mix_labels)}amix=inputs={len(mix_labels)}:duration=first:normalize=0,alimiter=limit=0.95:attack=5:release=50[aout]")
    cmd += [
        "-filter_complex", ";".join(chains), "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(out_video),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"BGM mix failed:\n{res.stderr}")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble a deadpan comedy AI commercial from a JSON manifest.")
    parser.add_argument("--manifest", required=True, help="Path to project manifest JSON (see templates/project.example.json)")
    parser.add_argument("--no-bgm", action="store_true", help="Skip BGM cues and keep dry dialogue + SFX")
    parser.add_argument("--no-subtitles", action="store_true", help="Skip subtitle generation/burn-in/softsub muxing")
    args = parser.parse_args()

    manifest_path = Path(args.manifest).resolve()
    base_dir = manifest_path.parent
    m = json.loads(manifest_path.read_text(encoding="utf-8"))

    width = int(m.get("width", 1280))
    height = int(m.get("height", 720))
    fps = int(m.get("fps", 24))
    prefix = m.get("prefix", "film")
    out_dir = resolve_path(base_dir, m.get("output_dir", "outputs"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assets_pkg_dir = out_dir / "packaging"

    clean_master = out_dir / f"{prefix}_clean_{height}p.mp4"
    clean_softsub = out_dir / f"{prefix}_clean_softsub_{height}p.mp4"
    packaged_out = out_dir / f"{prefix}_packaged_{height}p.mp4"

    anchors: dict[str, float] = {}
    timeline_cursor = 0.0
    sub_report = None
    mix_report = []

    with tempfile.TemporaryDirectory(prefix="comedy_asm_") as tmpdir:
        tmp = Path(tmpdir)
        parts: list[Path] = []

        for scene in m.get("scenes", []):
            sid = scene["id"]
            src = resolve_path(base_dir, scene["file"])
            if not src.exists():
                raise FileNotFoundError(f"Missing scene file: {src}")
            dst = tmp / f"{sid}.mp4"
            anchors[sid] = round(timeline_cursor, 3)

            if "lcut" in scene:
                build_lcut_scene(src, dst, scene["lcut"], width, height, fps, tmp)
            elif "splices" in scene:
                sp_durs = build_spliced_scene(src, dst, scene["splices"], base_dir, width, height, fps, tmp)
                sp_cursor = timeline_cursor
                for sp in scene["splices"]:
                    an = sp.get("anchor_name")
                    if an and an in sp_durs:
                        anchors[an] = round(sp_cursor, 3)
                        sp_cursor += sp_durs[an] - 0.03
            else:
                normalize_clip(src, dst, width, height, fps, start=scene.get("start"), end=scene.get("end"))

            if "end_tag" in scene and scene["end_tag"].get("enabled", True):
                et = scene["end_tag"]
                assets_pkg_dir.mkdir(parents=True, exist_ok=True)
                tag_png = assets_pkg_dir / f"{sid}_end_tag.png"
                tagged = tmp / f"{sid}_tagged.mp4"
                render_subtle_end_tag(width, height, et["title"], et.get("subtitle", ""), tag_png)
                apply_end_tag_overlay(
                    dst, tag_png, tagged,
                    fade_in_start=float(et.get("fade_in_start", 13.8)),
                    fade_in_dur=float(et.get("fade_in_dur", 0.6)),
                    fade_out_start=float(et.get("fade_out_start", 17.6)),
                    fade_out_dur=float(et.get("fade_out_dur", 0.45)),
                    fps=fps,
                )
                dst = tagged

            parts.append(dst)
            timeline_cursor += probe_duration(dst)

            if scene.get("insert_intertitle_after") and m.get("intertitle"):
                it = m["intertitle"]
                it_png = tmp / "intertitle.png"
                it_mp4 = tmp / "intertitle.mp4"
                render_intertitle_card(width, height, it["text"], it.get("subtext", ""), it_png)
                build_intertitle_clip(it_png, it_mp4, width, height, duration=float(it.get("duration", 1.4)), fps=fps)
                anchors["intertitle"] = round(timeline_cursor, 3)
                parts.append(it_mp4)
                timeline_cursor += probe_duration(it_mp4)

        dry_clean = tmp / "dry_clean.mp4"
        concat_txt = tmp / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in parts) + "\n", encoding="utf-8")
        res = subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
             "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(dry_clean)],
            capture_output=True, text=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"Concat failed:\n{res.stderr}")

        pk = m.get("packaging", {})
        dry_packaged = tmp / "dry_packaged.mp4"
        pkg.package_video(
            input_path=str(dry_clean),
            output_path=str(dry_packaged),
            watermark=pk.get("watermark", "@Kolbo&YourIP"),
            watermark_opacity=float(pk.get("watermark_opacity", 0.50)),
            watermark_scale=float(pk.get("watermark_scale", 0.70)),
            attribution=pk.get("attribution", "Created with kolbo.ai"),
            outro_duration=float(pk.get("outro_duration", 2.0)),
            xfade_duration=float(pk.get("xfade", 0.4)),
            save_assets_dir=str(assets_pkg_dir),
            classic_ad_outro=bool(pk.get("classic_ad_outro", False)),
            brand=pk.get("brand", ""),
            slogan=pk.get("slogan", ""),
            eyebrow=pk.get("eyebrow", ""),
            ip_name=pk.get("ip_name", ""),
        )

        bgm_cues = [] if args.no_bgm else m.get("bgm_cues", [])
        mix_bgm_cues(dry_clean, clean_master, bgm_cues, anchors, base_dir)
        mix_report = mix_bgm_cues(dry_packaged, packaged_out, bgm_cues, anchors, base_dir)

        sub_cfg = m.get("subtitles", {})
        if not args.no_subtitles and sub_cfg.get("cues_file"):
            sub_dir = out_dir / "subtitles"
            sub_cmd = [
                sys.executable, str(SCRIPT_DIR / "build_subtitles.py"),
                "--cues", str(resolve_path(base_dir, sub_cfg["cues_file"])),
                "--offsets-json", json.dumps(anchors),
                "--output-dir", str(sub_dir),
                "--prefix", prefix,
                "--play-res-x", str(width),
                "--play-res-y", str(height),
            ]
            sub_res = subprocess.run(sub_cmd, capture_output=True, text=True)
            if sub_res.returncode != 0:
                raise RuntimeError(f"Subtitle generation failed:\n{sub_res.stderr}")
            sub_report = json.loads(sub_res.stdout)

            if sub_cfg.get("burn_in_packaged", True):
                ass_name = Path(sub_report["bilingual_ass"]).name
                pkg_sub_tmp = tmp / "packaged_sub.mp4"
                burn = subprocess.run(
                    ["ffmpeg", "-y", "-i", str(packaged_out), "-vf", f"ass={ass_name}",
                     "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                     "-c:a", "copy", "-movflags", "+faststart", str(pkg_sub_tmp)],
                    cwd=str(sub_dir), capture_output=True, text=True,
                )
                if burn.returncode != 0:
                    raise RuntimeError(f"Subtitle burn-in failed:\n{burn.stderr}")
                packaged_out.write_bytes(pkg_sub_tmp.read_bytes())

            if sub_cfg.get("mux_softsub_clean", True):
                mux = subprocess.run(
                    ["ffmpeg", "-y", "-i", str(clean_master),
                     "-i", sub_report["zh_srt"], "-i", sub_report["en_srt"],
                     "-map", "0:v", "-map", "0:a", "-map", "1:0", "-map", "2:0",
                     "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
                     "-metadata:s:s:0", "language=chi", "-metadata:s:s:0", "title=简体中文",
                     "-metadata:s:s:1", "language=eng", "-metadata:s:s:1", "title=English",
                     "-movflags", "+faststart", str(clean_softsub)],
                    capture_output=True, text=True,
                )
                if mux.returncode != 0:
                    raise RuntimeError(f"Soft-sub mux failed:\n{mux.stderr}")

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,codec_type,width,height,duration",
         "-show_entries", "format=duration,size", "-of", "json", str(packaged_out)],
        capture_output=True, text=True, check=True,
    )
    vol = subprocess.run(
        ["ffmpeg", "-i", str(packaged_out), "-af", "volumedetect", "-vn", "-sn", "-dn", "-f", "null", "NUL" if sys.platform == "win32" else "/dev/null"],
        capture_output=True, text=True,
    )
    vol_lines = [ln for ln in vol.stderr.splitlines() if "mean_volume" in ln or "max_volume" in ln]
    print(json.dumps({
        "clean_master": str(clean_master),
        "clean_softsub": str(clean_softsub) if sub_report else None,
        "packaged_output": str(packaged_out),
        "anchors": anchors,
        "bgm_cues_applied": mix_report,
        "subtitles": sub_report,
        "probe": json.loads(probe.stdout),
        "audio_levels": vol_lines,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
