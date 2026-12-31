#!/usr/bin/env python3
"""Portable dynamic-offset bilingual (ZH + EN) SRT & ASS subtitle builder.

Reads a JSON cue file with named timeline anchors (e.g. `s1`, `s2`, `s3`, `s3_p2`, `s3_p4`, `s4`)
so every cue stays locked to the millisecond even after trimming, L-cuts, or surgical shot splices.

Outputs inside `--output-dir`:
- <prefix>_zh.srt
- <prefix>_en.srt
- <prefix>_bilingual.srt
- <prefix>_bilingual.ass
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def fmt_srt(sec: float) -> str:
    ms_total = max(0, int(round(sec * 1000.0)))
    h, rem = divmod(ms_total, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_ass(sec: float) -> str:
    cs_total = max(0, int(round(sec * 100.0)))
    h, rem = divmod(cs_total, 360_000)
    m, rem = divmod(rem, 6_000)
    s, cs = divmod(rem, 100)
    return f"{h:d}:{m:02d}:{s:02d}.{cs:02d}"


def write_srt(path: Path, lines: list[tuple[float, float, str]]) -> None:
    blocks = [f"{idx}\n{fmt_srt(st)} --> {fmt_srt(en)}\n{text}\n" for idx, (st, en, text) in enumerate(lines, start=1)]
    path.write_text("\n".join(blocks), encoding="utf-8")


def write_ass(
    path: Path,
    cues: list[tuple[float, float, str, str]],
    title: str,
    play_res_x: int = 1280,
    play_res_y: int = 720,
    zh_font: str = "Microsoft YaHei",
    zh_size: int = 30,
    zh_margin_v: int = 56,
    en_font: str = "Segoe UI",
    en_size: int = 20,
    en_margin_v: int = 26,
) -> None:
    header = f"""[Script Info]
Title: {title}
ScriptType: v4.00+
PlayResX: {play_res_x}
PlayResY: {play_res_y}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: ZH,{zh_font},{zh_size},&H00FFFFFF,&H00FFFFFF,&H10000000,&H90000000,0,0,0,0,100,100,0.8,0,1,2.3,1.7,2,48,48,{zh_margin_v},1
Style: EN,{en_font},{en_size},&H00EEF2F6,&H00EEF2F6,&H10000000,&H90000000,0,0,0,0,100,100,0.3,0,1,2.0,1.5,2,48,48,{en_margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    for st, en, zh, en_txt in cues:
        a_st, a_en = fmt_ass(st), fmt_ass(en)
        events.append(f"Dialogue: 1,{a_st},{a_en},ZH,,0,0,0,,{zh}")
        events.append(f"Dialogue: 0,{a_st},{a_en},EN,,0,0,0,,{en_txt}")
    path.write_text(header + "\n".join(events) + "\n", encoding="utf-8")


def resolve_cues(cue_spec: dict, anchors: dict[str, float]) -> list[tuple[float, float, str, str]]:
    resolved: list[tuple[float, float, str, str]] = []
    for item in cue_spec.get("cues", []):
        anchor = item.get("anchor", "")
        base = float(anchors.get(anchor, 0.0)) if anchor else 0.0
        st = base + float(item["start"])
        en = base + float(item["end"])
        if en <= st:
            raise ValueError(f"Invalid cue timing ({st} -> {en}) for: {item}")
        resolved.append((st, en, item["zh"], item["en"]))
    resolved.sort(key=lambda x: x[0])
    return resolved


def main() -> int:
    parser = argparse.ArgumentParser(description="Build dynamic-offset bilingual ZH/EN SRT and ASS subtitle tracks.")
    parser.add_argument("--cues", required=True, help="Path to bilingual cues JSON (see templates/subtitles.example.json)")
    parser.add_argument("--offsets-json", default=None, help="JSON dict mapping anchor names to timeline start seconds")
    parser.add_argument("--output-dir", required=True, help="Directory to write generated SRT/ASS files")
    parser.add_argument("--prefix", default="film", help="Output filename prefix")
    parser.add_argument("--play-res-x", type=int, default=1280)
    parser.add_argument("--play-res-y", type=int, default=720)
    parser.add_argument("--zh-font", default="Microsoft YaHei")
    parser.add_argument("--zh-size", type=int, default=30)
    parser.add_argument("--zh-margin-v", type=int, default=56)
    parser.add_argument("--en-font", default="Segoe UI")
    parser.add_argument("--en-size", type=int, default=20)
    parser.add_argument("--en-margin-v", type=int, default=26)
    args = parser.parse_args()

    cue_spec = json.loads(Path(args.cues).read_text(encoding="utf-8"))
    anchors = dict(cue_spec.get("default_anchors", {}))
    if args.offsets_json:
        anchors.update({k: float(v) for k, v in json.loads(args.offsets_json).items()})

    cues = resolve_cues(cue_spec, anchors)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    zh_srt = out_dir / f"{args.prefix}_zh.srt"
    en_srt = out_dir / f"{args.prefix}_en.srt"
    bi_srt = out_dir / f"{args.prefix}_bilingual.srt"
    bi_ass = out_dir / f"{args.prefix}_bilingual.ass"

    write_srt(zh_srt, [(s, e, zh) for s, e, zh, _ in cues])
    write_srt(en_srt, [(s, e, en) for s, e, _, en in cues])
    write_srt(bi_srt, [(s, e, f"{zh}\n{en}") for s, e, zh, en in cues])
    write_ass(
        bi_ass,
        cues,
        title=cue_spec.get("title", args.prefix),
        play_res_x=args.play_res_x,
        play_res_y=args.play_res_y,
        zh_font=args.zh_font,
        zh_size=args.zh_size,
        zh_margin_v=args.zh_margin_v,
        en_font=args.en_font,
        en_size=args.en_size,
        en_margin_v=args.en_margin_v,
    )

    print(json.dumps({
        "cue_count": len(cues),
        "anchors": anchors,
        "zh_srt": str(zh_srt),
        "en_srt": str(en_srt),
        "bilingual_srt": str(bi_srt),
        "bilingual_ass": str(bi_ass),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
