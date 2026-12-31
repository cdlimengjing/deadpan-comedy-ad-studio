#!/usr/bin/env python3
"""Cross-platform watermark & minimalist attribution outro packager.

Zero-credit local packaging using Pillow (2x supersampled RGBA overlays with CJK/Latin fonts)
and FFmpeg (exact resolution matching, smooth fade transition, H.264 + AAC 48kHz stereo).
"""

from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT_BOLD_CANDIDATES = [
    r"C:\Windows\Fonts\Noto Sans SC Bold (TrueType).otf",
    r"C:\Windows\Fonts\NotoSansSC-VF.ttf",
    r"C:\Windows\Fonts\msyhbd.ttc",
    r"C:\Windows\Fonts\simhei.ttf",
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

FONT_MEDIUM_CANDIDATES = [
    r"C:\Windows\Fonts\Noto Sans SC Medium (TrueType).otf",
    r"C:\Windows\Fonts\Noto Sans SC (TrueType).otf",
    r"C:\Windows\Fonts\NotoSansSC-VF.ttf",
    r"C:\Windows\Fonts\msyh.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def load_font(candidates: list[str], size: int, override: str | None = None) -> ImageFont.FreeTypeFont:
    search = ([override] if override else []) + candidates
    for path in search:
        if path and os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def probe_video(path: str) -> dict:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "stream=codec_type,width,height,r_frame_rate,avg_frame_rate,duration",
        "-show_entries", "format=duration",
        "-of", "json", path,
    ]
    res = subprocess.run(cmd, check=True, capture_output=True, text=True)
    data = json.loads(res.stdout)
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if v_stream is None:
        raise RuntimeError(f"No video stream found in {path}")
    width = int(v_stream["width"])
    height = int(v_stream["height"])
    fps_str = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "24/1"
    num, den = fps_str.split("/")
    fps = float(num) / float(den) if float(den) != 0 else 24.0
    duration = float(v_stream.get("duration") or data.get("format", {}).get("duration") or 0.0)
    if duration <= 0:
        raise RuntimeError(f"Invalid duration ({duration}) in {path}")
    return {
        "width": width,
        "height": height,
        "fps": fps,
        "fps_str": fps_str if float(den) != 0 else "24/1",
        "duration": duration,
        "has_audio": a_stream is not None,
    }


def _text_size(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, spacing: int = 0) -> tuple[int, int]:
    if spacing == 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        return bbox[2] - bbox[0], bbox[3] - bbox[1]
    total_w = 0
    max_h = 0
    for i, ch in enumerate(text):
        bbox = draw.textbbox((0, 0), ch, font=font)
        total_w += bbox[2] - bbox[0]
        if i < len(text) - 1:
            total_w += spacing
        max_h = max(max_h, bbox[3] - bbox[1])
    return total_w, max_h


def _draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    center_x: float,
    top_y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: int = 0,
) -> float:
    widths = []
    min_top = 10**6
    max_bot = -10**6
    for ch in text:
        bbox = draw.textbbox((0, 0), ch, font=font)
        widths.append(bbox[2] - bbox[0])
        min_top = min(min_top, bbox[1])
        max_bot = max(max_bot, bbox[3])
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    x = center_x - total_w / 2.0
    baseline_offset = -min_top
    for ch, w in zip(text, widths):
        bbox = draw.textbbox((0, 0), ch, font=font)
        draw.text((x - bbox[0], top_y + baseline_offset), ch, font=font, fill=fill)
        x += w + tracking
    return top_y + (max_bot - min_top)


def render_watermark_overlay(
    width: int,
    height: int,
    watermark_text: str,
    out_path: Path,
    opacity: float = 0.50,
    font_scale: float = 0.70,
    font_medium: str | None = None,
) -> None:
    """Render a minimal pure-text top-right watermark (no border/box/pill)."""
    scale = 2
    cw, ch = width * scale, height * scale
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))

    font_px = max(11, int(round(height * 0.029 * font_scale))) * scale
    font = load_font(FONT_MEDIUM_CANDIDATES, font_px, override=font_medium)

    probe_draw = ImageDraw.Draw(canvas)
    bbox = probe_draw.textbbox((0, 0), watermark_text, font=font)
    text_w = bbox[2] - bbox[0]

    margin_right = int(round(cw * 0.030))
    margin_top = int(round(ch * 0.038))
    x = cw - margin_right - text_w - bbox[0]
    y = margin_top - bbox[1]

    alpha = max(0, min(255, int(round(255 * opacity))))
    shadow_alpha = max(0, min(255, int(round(alpha * 0.53))))

    shadow_layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(shadow_layer)
    s_draw.text((x, y + max(1, int(round(1.2 * scale)))), watermark_text, font=font, fill=(0, 0, 0, shadow_alpha))
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=1.5 * scale))
    canvas.alpha_composite(shadow_layer)

    text_layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    t_draw = ImageDraw.Draw(text_layer)
    t_draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, alpha))
    canvas.alpha_composite(text_layer)

    canvas.resize((width, height), Image.Resampling.LANCZOS).save(out_path, "PNG")


def render_minimal_watermark_outro(
    width: int,
    height: int,
    watermark: str,
    attribution: str,
    out_path: Path,
    font_medium: str | None = None,
) -> None:
    """Render a minimalist pure-black watermark outro card (best for deadpan comedy endings)."""
    scale = 2
    cw, ch = width * scale, height * scale
    canvas = Image.new("RGB", (cw, ch), (0, 0, 0))
    draw = ImageDraw.Draw(canvas, "RGBA")

    main_font = load_font(FONT_MEDIUM_CANDIDATES, max(16, int(round(height * 0.033))) * scale, override=font_medium)
    sub_font = load_font(FONT_MEDIUM_CANDIDATES, max(11, int(round(height * 0.0195))) * scale, override=font_medium)

    cx = cw / 2.0
    tracking_main = max(1, int(round(width * 0.0008))) * scale
    tracking_sub = max(1, int(round(width * 0.0012))) * scale

    main_h = _text_size(draw, watermark, main_font, tracking_main)[1]
    sub_h = _text_size(draw, attribution, sub_font, tracking_sub)[1] if attribution else 0
    gap = int(round(height * 0.017)) * scale if attribution else 0
    top_y = (ch - (main_h + gap + sub_h)) / 2.0

    main_bottom = _draw_tracked_text(draw, cx, top_y, watermark, main_font, (245, 245, 245, 228), tracking=tracking_main)
    if attribution:
        _draw_tracked_text(draw, cx, main_bottom + gap, attribution, sub_font, (198, 182, 148, 170), tracking=tracking_sub)

    canvas.resize((width, height), Image.Resampling.LANCZOS).save(out_path, "PNG")


def render_classic_ad_outro(
    width: int,
    height: int,
    eyebrow: str,
    brand: str,
    slogan: str,
    ip_name: str,
    attribution: str,
    out_path: Path,
    font_bold: str | None = None,
    font_medium: str | None = None,
) -> None:
    """Render an optional black & champagne-gold commercial outro card."""
    y_idx = [((y / max(1, height - 1)) - 0.48) * 2.0 for y in range(height)]
    x_idx = [((x / max(1, width - 1)) - 0.50) * 2.0 for x in range(width)]

    bg = Image.new("RGB", (width, height))
    pixels = bg.load()
    aspect = width / max(1, height)
    for y in range(height):
        dy = y_idx[y]
        for x in range(width):
            dx = x_idx[x] * (aspect / 1.55)
            d = math.sqrt(dx * dx + dy * dy)
            glow = (max(0.0, 1.0 - min(1.0, d / 1.18))) ** 2.1
            pixels[x, y] = (int(round(5 + 24 * glow)), int(round(6 + 18 * glow)), int(round(9 + 11 * glow)))

    canvas = bg.convert("RGBA")
    draw = ImageDraw.Draw(canvas)

    eyebrow_font = load_font(FONT_MEDIUM_CANDIDATES, max(12, int(round(height * 0.025))), override=font_medium)
    title_font = load_font(FONT_BOLD_CANDIDATES, max(28, int(round(height * 0.088))), override=font_bold)
    slogan_font = load_font(FONT_MEDIUM_CANDIDATES, max(16, int(round(height * 0.036))), override=font_medium)
    footer_bold = load_font(FONT_BOLD_CANDIDATES, max(13, int(round(height * 0.026))), override=font_bold)
    footer_med = load_font(FONT_MEDIUM_CANDIDATES, max(13, int(round(height * 0.025))), override=font_medium)

    cx = width / 2.0
    if eyebrow:
        _draw_tracked_text(draw, cx, height * 0.285, eyebrow, eyebrow_font, (222, 184, 114, 215), tracking=max(2, int(round(width * 0.0045))))

    title_bottom = _draw_tracked_text(draw, cx, height * 0.375, brand, title_font, (250, 245, 234, 255), tracking=max(2, int(round(width * 0.003))))
    line_y = int(round(title_bottom + height * 0.055))
    half_line = int(round(width * 0.19))
    for i in range(-half_line, half_line + 1):
        alpha = int(round(190 * (1.0 - (abs(i) / max(1, half_line)) ** 1.4)))
        draw.line([(int(round(cx + i)), line_y), (int(round(cx + i)), line_y + 1)], fill=(226, 188, 116, alpha))

    if slogan:
        _draw_tracked_text(draw, cx, line_y + height * 0.052, slogan, slogan_font, (228, 224, 214, 232), tracking=max(1, int(round(width * 0.0018))))

    footer_text = f"{attribution}   |   {ip_name}" if (attribution and ip_name) else (attribution or ip_name)
    if footer_text:
        _draw_tracked_text(draw, cx, height * 0.805, footer_text, footer_bold if not attribution else footer_med, (224, 204, 160, 230))

    canvas.convert("RGB").save(out_path, "PNG")


def package_video(
    input_path: str,
    output_path: str,
    watermark: str = "@Kolbo&YourIP",
    watermark_opacity: float = 0.50,
    watermark_scale: float = 0.70,
    attribution: str = "Created with kolbo.ai",
    eyebrow: str = "",
    brand: str = "",
    slogan: str = "",
    ip_name: str = "",
    outro_duration: float = 2.0,
    xfade_duration: float = 0.4,
    save_assets_dir: str | None = None,
    classic_ad_outro: bool = False,
    font_bold: str | None = None,
    font_medium: str | None = None,
) -> dict:
    info = probe_video(input_path)
    w, h = info["width"], info["height"]
    fps_str = info["fps_str"]
    main_dur = info["duration"]
    has_audio = info["has_audio"]

    xfade = min(xfade_duration, main_dur * 0.4, outro_duration * 0.4)
    xfade_offset = max(0.0, main_dur - xfade)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="comedy_pkg_") as tmpdir:
        tmp = Path(tmpdir)
        wm_png = tmp / "watermark_overlay.png"
        outro_png = tmp / "outro_card.png"

        render_watermark_overlay(w, h, watermark, wm_png, opacity=watermark_opacity, font_scale=watermark_scale, font_medium=font_medium)
        if classic_ad_outro:
            render_classic_ad_outro(w, h, eyebrow, brand, slogan, ip_name, attribution, outro_png, font_bold=font_bold, font_medium=font_medium)
        else:
            render_minimal_watermark_outro(w, h, watermark, attribution, outro_png, font_medium=font_medium)

        if save_assets_dir:
            sdir = Path(save_assets_dir)
            sdir.mkdir(parents=True, exist_ok=True)
            (sdir / "watermark_overlay.png").write_bytes(wm_png.read_bytes())
            (sdir / "outro_card.png").write_bytes(outro_png.read_bytes())

        fade_in_d = 0.6 if classic_ad_outro else 0.35
        fade_out_d = 0.6 if classic_ad_outro else 0.45
        fade_out_start = max(0.0, outro_duration - fade_out_d)

        inputs = [
            "-i", input_path,
            "-loop", "1", "-t", f"{outro_duration:.3f}", "-framerate", fps_str, "-i", str(outro_png),
            "-i", str(wm_png),
        ]

        v_filter = (
            f"[0:v]settb=AVTB,fps={fps_str},format=yuv420p[main_base];"
            f"[2:v]format=rgba[wm];"
            f"[main_base][wm]overlay=0:0:format=auto,format=yuv420p,settb=AVTB[main_wm];"
            f"[1:v]scale={w}:{h},setsar=1,fps={fps_str},format=yuv420p,"
            f"fade=t=in:st=0:d={fade_in_d:.3f}:color=black,fade=t=out:st={fade_out_start:.3f}:d={fade_out_d:.3f}:color=black,settb=AVTB[outro_v];"
            f"[main_wm][outro_v]xfade=transition=fade:duration={xfade:.3f}:offset={xfade_offset:.3f},format=yuv420p[vout]"
        )

        if has_audio:
            inputs += ["-f", "lavfi", "-t", f"{outro_duration:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]
            a_filter = (
                f"[0:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[main_a];"
                f"[3:a]aformat=sample_fmts=fltp:channel_layouts=stereo[outro_a];"
                f"[main_a][outro_a]acrossfade=d={xfade:.3f}:c1=tri:c2=tri[aout]"
            )
        else:
            total_dur = main_dur + outro_duration - xfade
            inputs += ["-f", "lavfi", "-t", f"{total_dur:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]
            a_filter = "[3:a]aformat=sample_fmts=fltp:channel_layouts=stereo[aout]"

        cmd = [
            "ffmpeg", "-y", *inputs,
            "-filter_complex", f"{v_filter};{a_filter}",
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-movflags", "+faststart", output_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"FFmpeg failed (code {res.returncode}):\n{res.stderr}")

    return {
        "input": info,
        "output": probe_video(output_path),
        "xfade": xfade,
        "outro_duration": outro_duration,
        "output_path": str(Path(output_path).resolve()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Add pure-text top-right watermark & minimalist black-screen outro.")
    parser.add_argument("--input", required=True, help="Input video path")
    parser.add_argument("--output", required=True, help="Output video path")
    parser.add_argument("--watermark", default="@Kolbo&YourIP", help="Top-right & outro watermark text")
    parser.add_argument("--watermark-opacity", type=float, default=0.50, help="Watermark opacity 0.0-1.0 (default: 0.50)")
    parser.add_argument("--watermark-scale", type=float, default=0.70, help="Watermark font scale (default: 0.70)")
    parser.add_argument("--attribution", default="Created with kolbo.ai", help="Mandatory platform attribution line on outro")
    parser.add_argument("--eyebrow", default="", help="Classic ad outro eyebrow line")
    parser.add_argument("--brand", default="", help="Classic ad outro main title")
    parser.add_argument("--slogan", default="", help="Classic ad outro tagline")
    parser.add_argument("--ip-name", default="", help="Classic ad outro creator IP name")
    parser.add_argument("--outro-duration", type=float, default=2.0, help="Outro card duration in seconds")
    parser.add_argument("--xfade", type=float, default=0.4, help="Crossfade duration in seconds")
    parser.add_argument("--classic-ad-outro", action="store_true", help="Use black-gold commercial ad card instead of 2s black watermark")
    parser.add_argument("--font-bold", default=None, help="Optional custom bold font path")
    parser.add_argument("--font-medium", default=None, help="Optional custom medium/regular font path")
    parser.add_argument("--save-assets-dir", default=None, help="Optional directory to save overlay/outro PNGs")
    args = parser.parse_args()

    result = package_video(
        input_path=args.input,
        output_path=args.output,
        watermark=args.watermark,
        watermark_opacity=args.watermark_opacity,
        watermark_scale=args.watermark_scale,
        attribution=args.attribution,
        eyebrow=args.eyebrow,
        brand=args.brand,
        slogan=args.slogan,
        ip_name=args.ip_name,
        outro_duration=args.outro_duration,
        xfade_duration=args.xfade,
        save_assets_dir=args.save_assets_dir,
        classic_ad_outro=args.classic_ad_outro,
        font_bold=args.font_bold,
        font_medium=args.font_medium,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
