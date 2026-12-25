#!/usr/bin/env python3
"""Deterministic production QA checker: asset refs, 7-field completeness, moderation pre-check, and cost estimate."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MODERATION_RULES = [
    (r"血浆|鲜血喷溅|断肢|碎尸|爆头|gore|dismember|behead", "建议转译为：朱砂红光影/暗红液体倒影/碎裂机械或面具/剪影切镜"),
    (r"自杀|割腕|跳楼自尽|suicide|self-harm", "建议转译为：天台边缘迎风孤独背影/紧握栏杆特写"),
    (r"裸体|赤裸|色情|情色|nude|nsfw|naked", "建议转译为：优雅晚装/高级时装廓形与柔和肩颈光影"),
]


def check_project(path: Path, unit_price: float, retry_factor: float) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []

    data = json.loads(path.read_text(encoding="utf-8"))
    assets = data.get("assets", [])
    shots = data.get("shots", [])
    project = data.get("project", {})

    asset_ids = {a.get("id", "").strip() for a in assets if a.get("id")}
    if not asset_ids:
        errors.append("No assets defined in project.json (need at least CH-*/SC-* 3-view assets)")

    seen_shots: set[str] = set()
    total_sec = 0.0

    for idx, shot in enumerate(shots, start=1):
        sid = str(shot.get("id", f"S{idx:02d}")).strip()
        dur = float(shot.get("duration_sec", 0) or 0)
        total_sec += dur

        if dur <= 0:
            errors.append(f"[{sid}] duration_sec must be > 0")
        elif dur > 30:
            warnings.append(f"[{sid}] duration_sec={dur}s exceeds 30s; consider splitting into smaller shots")

        # 1. Check bound assets exist (allow previous shot tail frames like S01_lastframe / S01尾帧)
        bound = shot.get("assets", [])
        if not bound:
            errors.append(f"[{sid}] Field 1 missing: assets list is empty")
        for ref in bound:
            clean_ref = str(ref).lstrip("@").strip()
            tail_match = re.match(r"^(S\d+)(?:_lastframe|尾帧)$", clean_ref)
            if tail_match:
                parent_id = tail_match.group(1)
                if parent_id not in seen_shots:
                    errors.append(f"[{sid}] Tail-frame reference '{ref}' points to undefined/future shot '{parent_id}'")
            elif clean_ref not in asset_ids:
                errors.append(f"[{sid}] Dangling asset reference '{ref}' not found in assets table {sorted(asset_ids)}")

        # 2. Check mandatory 7 fields
        if not str(shot.get("method", "")).strip():
            errors.append(f"[{sid}] Field 2 missing: continuity generation method")
        beats = shot.get("timeline_beats", [])
        if not beats or not isinstance(beats, list):
            errors.append(f"[{sid}] Field 3 missing: second-by-second timeline_beats")
        vprompt = str(shot.get("video_prompt", "")).strip()
        if not vprompt:
            errors.append(f"[{sid}] Field 4 missing: video_prompt")
        else:
            if "不要背景音乐" not in vprompt and "no bgm" not in vprompt.lower() and "no background music" not in vprompt.lower():
                warnings.append(f"[{sid}] video_prompt should explicitly disable auto BGM ('不要背景音乐')")
            if "不要字幕" not in vprompt and "no subtitle" not in vprompt.lower():
                warnings.append(f"[{sid}] video_prompt should explicitly disable auto subtitles ('不要字幕')")
        if "dialogue" not in shot:
            errors.append(f"[{sid}] Field 5 missing: dialogue (use '无' if silent)")
        if "voice_prompt" not in shot:
            errors.append(f"[{sid}] Field 6 missing: voice_prompt (use '无' if no dialogue)")
        sfx_bgm = shot.get("sfx_bgm", {})
        if not isinstance(sfx_bgm, dict) or not any(str(sfx_bgm.get(k, "")).strip() for k in ("ambience", "sfx", "bgm")):
            errors.append(f"[{sid}] Field 7 missing: sfx_bgm (ambience / sfx / bgm)")

        # 3. Moderation pre-check across prompts
        combined_text = " ".join([
            str(shot.get("keyframe_prompt", "")),
            vprompt,
            " ".join(str(b) for b in beats),
        ])
        for pattern, advice in MODERATION_RULES:
            m = re.search(pattern, combined_text, re.IGNORECASE)
            if m:
                warnings.append(f"[{sid}] Moderation risk word '{m.group(0)}' detected -> {advice}")

        seen_shots.add(sid)

    target_dur = float(project.get("target_duration_sec", 0) or 0)
    if target_dur > 0 and abs(total_sec - target_dur) > max(5.0, target_dur * 0.25):
        warnings.append(
            f"Total shot duration ({total_sec:.1f}s) deviates significantly from target_duration_sec ({target_dur:.1f}s)"
        )

    summary = {
        "title": project.get("title", "Untitled"),
        "asset_count": len(asset_ids),
        "shot_count": len(shots),
        "total_duration_sec": round(total_sec, 1),
        "est_draft_cost": round(total_sec * unit_price * 0.4 * retry_factor, 2),
        "est_hd_cost": round(total_sec * unit_price * retry_factor, 2),
    }
    return errors, warnings, summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Virtual Film Crew project.json before rendering.")
    parser.add_argument("project_json", help="Path to 00_docs/project.json")
    parser.add_argument("--unit-price", type=float, default=0.20, help="Estimated HD video cost per second (CNY, default 0.20)")
    parser.add_argument("--retry-factor", type=float, default=2.0, help="Expected average retries per shot (default 2.0)")
    args = parser.parse_args()

    path = Path(args.project_json).resolve()
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    errors, warnings, summary = check_project(path, args.unit_price, args.retry_factor)

    print(f"=== Production QA Report: {summary['title']} ===")
    print(f"  Assets          : {summary['asset_count']}")
    print(f"  Shots           : {summary['shot_count']} (Total {summary['total_duration_sec']}s)")
    print(f"  Est. Draft 480P : ~{summary['est_draft_cost']} 元 (retry x{args.retry_factor})")
    print(f"  Est. HD Render  : ~{summary['est_hd_cost']} 元 (unit {args.unit_price} 元/秒, retry x{args.retry_factor})")

    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print(f"\nBlocking Errors ({len(errors)}):")
        for e in errors:
            print(f"  [ERR]  {e}")
        return 1

    print("\n[PASS] All deterministic asset, 7-field, and continuity checks passed!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
