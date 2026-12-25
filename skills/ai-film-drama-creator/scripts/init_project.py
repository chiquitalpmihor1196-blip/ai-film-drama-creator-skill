#!/usr/bin/env python3
"""Initialize a standardized AI Film / Short Drama / Comic Drama project workspace."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SUBDIRS = [
    "00_docs",
    "01_assets",
    "02_keyframes",
    "03_videos",
    "04_audio",
    "05_export",
]


def build_starter_project(title: str, fmt: str, aspect: str, director_style: str) -> dict:
    return {
        "schema_version": "1.2",
        "version": "v1.0",
        "project": {
            "title": title,
            "format": fmt,
            "aspect_ratio": aspect,
            "target_duration_sec": 20,
            "audience": "18-30岁喜爱强反转与电影感视听的短视频观众",
            "purpose": "抖音/小红书连载涨粉试水",
            "director_style": director_style,
            "color_palette": ["#141E22", "#1A4D3E", "#C82829"],
            "global_style_anchor": "写实成人向电影质感，高对比冷青阴影与猩红点缀光，锐利光影层次，无文字无水印",
            "nine_grid_prompt": "引用@CH-01、@SC-01，3x3九宫格电影分镜设定图，统一冷青与猩红光影色温，无文字无编号……",
            "packaging": {
                "cover_prompt": "竖屏高点击封面图，强情绪反差特写，上方预留标题安全区……",
                "titles": [
                    "凌晨末班地铁显示13人，可我数遍车厢只有12个活人…",
                    "千万别在末班地铁看车窗倒影！第13位乘客就在你身后",
                    "一镜封神！用AI虚拟剧组手搓规则怪谈悬疑漫剧"
                ]
            },
        },
        "assets": [
            {
                "id": "CH-01",
                "type": "character",
                "name": "主角三视图",
                "file": "01_assets/CH-01_主角三视图.png",
                "prompt": "角色三视图设定表（正面、侧面、背面全身，纯灰中性背景平光）……",
                "voice_profile": "24岁低沉克制青年声线，自然气口，语速偏慢",
            },
            {
                "id": "SC-01",
                "type": "scene",
                "name": "主场景三视图",
                "file": "01_assets/SC-01_主场景三视图.png",
                "prompt": "空无一人的主场景三视图概念设定表（正面全景、反向机位、俯视布局）……",
            },
            {
                "id": "P-01",
                "type": "prop",
                "name": "核心视觉道具",
                "file": "01_assets/P-01_核心道具.png",
                "prompt": "核心视觉道具特写设定图……",
            },
        ],
        "shots": [
            {
                "id": "S01",
                "duration_sec": 4,
                "emotion_score": 6,
                "shot_spec": "特写 · 微仰拍 · 缓慢推近",
                "assets": ["P-01", "SC-01"],
                "method": "首帧参考（图生视频 I2V）｜先跑 480P 样片确认再高清渲染",
                "timeline_beats": [
                    "00:00-00:01：环境建立，道具在冷光下微微震动",
                    "00:01-00:03：异常变化发生，光线骤闪切换氛围",
                    "00:03-00:04：镜头缓慢推近定格，为 S02 留出视线衔接",
                ],
                "keyframe_prompt": "引用@P-01、@SC-01，竖屏9:16特写……",
                "video_prompt": "不要背景音乐，不要字幕，开场不要黑屏。引用@P-01、@SC-01……",
                "dialogue": "画外音：欢迎来到第13号车厢。",
                "dialogue_speaker": "广播",
                "voice_prompt": "冰冷平淡电子播报女声，带轻微老旧喇叭电流杂音",
                "sfx_bgm": {
                    "ambience": "低频环境底噪持续铺底（-30dB）",
                    "sfx": "00:01 电流闪烁爆裂声；00:02 电子提示音嘀",
                    "bgm": "极低频悬疑嗡鸣渐入，暂无主旋律",
                },
                "edit_notes": "掐头0.3s去尾0.3s，结尾接J-Cut延入S02",
            }
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold an AI Film/Drama production workspace.")
    parser.add_argument("project_dir", help="Target directory for the new drama project")
    parser.add_argument("--title", default="未命名AI短片", help="Project title")
    parser.add_argument("--format", default="AI漫剧", help="Format: AI漫剧 / AI真人短剧 / AI电影")
    parser.add_argument("--aspect", default="9:16", help="Aspect ratio: 9:16 / 16:9 / 2.39:1")
    parser.add_argument("--director", default="今敏 + 大卫·芬奇", help="Selected director visual style")
    parser.add_argument("--force", action="store_true", help="Overwrite existing project.json")
    args = parser.parse_args()

    root = Path(args.project_dir).resolve()
    for sub in SUBDIRS:
        (root / sub).mkdir(parents=True, exist_ok=True)

    proj_file = root / "00_docs" / "project.json"
    if proj_file.exists() and not args.force:
        print(f"Skipped existing {proj_file} (pass --force to overwrite)")
    else:
        data = build_starter_project(args.title, args.format, args.aspect, args.director)
        proj_file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[OK] Created {proj_file}")

    print(f"[OK] Workspace ready at: {root}")
    for sub in SUBDIRS:
        print(f"  - {sub}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
