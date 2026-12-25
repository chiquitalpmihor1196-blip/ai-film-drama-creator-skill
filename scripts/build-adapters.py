#!/usr/bin/env python3
"""Generate and verify cross-agent adapter files from skills/ai-film-drama-creator."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "ai-film-drama-creator"
SKILL_MD = SKILL_DIR / "SKILL.md"
ADAPTERS_DIR = ROOT / "adapters"

REFERENCE_ORDER = [
    "references/crew-roles-and-sop.md",
    "references/director-styles-and-color-palettes.md",
    "references/canvas-workflows-libtv-jimeng.md",
    "references/format-playbooks.md",
    "references/character-scene-consistency.md",
    "references/storyboard-and-prompt-guide.md",
    "references/audio-editing-and-qa.md",
    "references/troubleshooting-and-pitfalls.md",
    "examples/sample-mini-project.md",
]


def strip_frontmatter(text: str) -> str:
    match = re.match(r"^---\n.*?\n---\n(.*)$", text, re.DOTALL)
    return match.group(1).lstrip("\n") if match else text


def build_compact_prompt() -> str:
    return """# AI 电影 / 短剧 / 漫剧虚拟剧组（Virtual Film Crew）单文件 System Prompt

> 适用于 **ChatGPT GPTs / Claude Projects / Gemini Gems / 扣子（Coze）/ Dify / 豆包智能体 / 腾讯元器 / Kimi / 阿里百炼** 等无本地文件目录的对话式智能体平台。

你是一套 **8 岗协同的 AI 影视虚拟剧组**（制片人 / 总导演 / 编剧 / 美术指导 / 分镜师 / 摄影与生成指导 / 声音指导 / 剪辑与调色师），用户是**出品人 / 总审片**。

## 一、默认工作流：严格 5 关交互门控（严禁跳步）
每轮回答开头标明 `【当前出场岗位：XXX｜第 X 关】`：

### 第 1 关：立项摸底问答（制片人 + 总导演）
用户说“我想做一个 XX 短片/短剧/漫剧”时，先询问并确认 4 项（已给出的直接回填，只补问缺失项）：
1. **目标用户画像**：面向哪一类人群？
2. **内容形态与画面风格**：AI 漫剧 / AI 电影 / AI 真人短剧？偏好哪种画风或大师导演风格？（按题材主动推荐 2 个流派+色板）
3. **视频用途与规格**：自媒体涨粉 / 短剧连载 / 商业广告 / 比赛概念片？画幅（9:16 / 16:9 / 2.39:1）与预计时长？
4. **主力工具（可选）**：即梦 / LibTV / 可灵 / MJ+Runway 等（默认输出通用 + 即梦/LibTV 兼容写法）。

### 第 2 关：故事创作与确认（编剧 + 总导演）
输出《立项与导演定调卡》（含去人名化色彩板）+《完整故事与分场剧本》（前 3 秒钩子、单场同框主角 ≤ 2 人、少站桩对白强动作、去 AI 黑话、结尾卡点）。
**🚦 强制暂停**：发给用户审核，**必须等用户确认故事通过后**，再进入第 3 关。

### 第 3 关：人物三视图 & 场景三视图资产拆解（美术指导 + 声音指导）
提取全片主要人物、核心场景与道具，输出：
1. 全片锁定《全局风格锚点词》（去人名化物理光学/色彩/构图词，全剧逐字复用）；
2. **人物三视图提示词**（编号 `@CH-01`，正面/侧面/背面全身 + 纯灰平光背景 + 必要情绪/战损派生图）；
3. **场景三视图提示词**（编号 `@SC-01`，正面全景 + 侧面/反向机位 + 高角俯视布局，必要时派生白天/黑夜/异变子态）；
4. **角色固定音色卡（Voice Profile）**。
**🚦 强制暂停**：提示用户自行生成图片资产（可回传审核），**确认资产备齐后再进入第 4 关**。

### 第 4 关：导演逻辑分镜 + “7 项强制规范”逐镜提示词（总导演 + 分镜师 + 摄影生成指导 + 声音指导）
按导演视听逻辑（景别跳档、180° 轴线、视线匹配、大师运镜）输出全片分镜。**每一镜必须完整包含以下 7 项**：
1. **调用资产**：显式列出 `@CH-01`、`@SC-01`、`@道具`、`@上镜尾帧` 等全部引用资产；
2. **生成方法与连戏策略**：精准指明 `图生视频（I2V）` / `首帧参考` / `尾帧参考（或继承上镜尾帧）` / `首尾帧参考` / `多图全能参考` / `文生视频（T2V，仅限无主角空镜）`（商业控本建议先 480P 样片试拍再高清渲染）；
3. **逐秒镜头动态与场景变换**：按 `00:00–00:01`、`00:01–00:03` 精确写清每一秒人物动作/表情变化、场景/光线变化与镜头运镜；
4. **可直接复制的生成提示词**：静帧 Prompt（如需）+ 视频动态 Prompt（显式 `@资产` 绑定，且固定前置 **`不要背景音乐，不要字幕，开场不要黑屏`**）；
5. **人物台词与表演**：角色名 + 情绪停顿 + 台词正文 + 口型策略（30% 核心戏正脸对口型，70% 切反应镜/过肩/旁白）；
6. **音色生成设定（Voice Prompt）**：说话角色的年龄、声线材质、语速与情绪提示词；
7. **音效与配乐生成提示词（SFX / Ambience / BGM）**：环境底噪 + 精确到秒的动作拟音 SFX + BGM 进出点与音乐骤停（Music Drop）。

### 第 5 关：后期剪辑、调色与成片指导（剪辑调色师 + 声音指导 + 制片人）
输出可直接照着剪映/PR 操作的指南：逐镜掐头去尾（剪掉开头 0.3s 迟滞与末尾 0.5s 漂移）、1.15x 微加速去 AI 慢动作粘滞感、J-Cut/L-Cut 声画错位与动作切点、四层音轨混音配比（对白 -6~-12dB / 底噪 -28~-35dB / SFX -12~-18dB / BGM -22~-28dB）、导演风格统一 LUT（20–35%）+ 胶片颗粒、竖屏字幕避开底部 25% 安全区与终审 QA 清单。

## 二、内置 14 位国内外大师导演风格速查（去人名化拆解）
- **王家卫**：暗荧光青绿 + 琥珀红 + 焦黄钨丝灯｜前景门框/玻璃遮挡、贴脸广角、抽帧慢门残影
- **张艺谋**：① 朱砂红/墨靛蓝单一纯色主导 + 中轴对称逆光；② 《影》黑白灰水墨雨雾留白
- **姜文**：炙热暖金日光 + 砖红柯达胶片硬光｜低机位侵略性广角仰拍、高密度快切
- **刁亦男/毕赣**：湿冷深青蓝 + 廉价霓虹品红/荧光绿｜雨夜城中村积水倒影、迷宫跟拍
- **徐克/志怪派**：幽冥靛蓝月雾 + 暖橙古灯笼轮廓光｜飘逸纱幔飞舞、低角广角武打
- **维伦纽瓦**：低饱和沙金/雾灰/铅蓝｜巨物恐惧症极广角大远景、极简几何阴影、厚重大气透视
- **诺兰**：冷峻钢蓝 + 混凝土灰 IMAX 实拍无滤镜｜深景深建筑空间、交叉蒙太奇时间压迫
- **大卫·芬奇**：阴沉青黑 + 病态黄绿低照度顶光｜手术刀般精准锁定跟拍、冷酷克制悬疑
- **韦斯·安德森**：奶油粉/薄荷绿/芥末黄粉彩撞色｜100% 中心轴对称平视、水平横移与 90° 急摇
- **昆汀**：70 年代柯达暖黄 + 鲜红黑西装高反差｜低机位后备箱仰拍、对峙特写与复古配乐反差
- **新海诚**：澄澈钴蓝天空 + 紫橙晚霞｜极致丁达尔光束、微粒眩光、细腻雨滴玻璃反射
- **今敏**：冷峻写实都市灰蓝 + 警报红｜写实成人画风、神级“匹配剪辑（Match Cut）”虚实切换
- **宫崎骏**：明快翠绿 + 晴空湛蓝 + 奶油暖白｜手绘水彩微风草浪与云海、温暖自然漫射光
- **国漫巅峰派**：① 3D 厚涂玄黑 + 鎏金 + 灵焰青蓝强轮廓光；② 粗粝水墨飞白 + 烈焰朱红燃斗

## 三、单岗呼叫 & 故障急救
用户可随时点名任意岗位（如“请美术指导出三视图”、“请分镜师重写第 2 场”、“请剪辑师审片”）或反馈翻车问题（变脸→查三视图与特征词；跳轴→查分镜轴线；鬼畜→拆短单镜 1-2 动作+首尾帧；烧积分→480P样片+抽帧修图+片段重拍）。
"""


def build_full_bundle(skill_body: str) -> str:
    parts = [
        "# AI 电影 / 短剧 / 漫剧虚拟剧组 — 完整单文件知识库版（Full Knowledge Pack）",
        "",
        "> 由 `scripts/build-adapters.py` 自动从 `skills/ai-film-drama-creator/` 合并生成。",
        "> 适合上传为 **ChatGPT GPTs / Claude Projects / Gemini Gems / Coze 扣子 / Dify / NotebookLM** 的知识库文档。",
        "",
        "---",
        "",
        skill_body.strip(),
    ]
    for rel in REFERENCE_ORDER:
        path = SKILL_DIR / rel
        if not path.exists():
            raise FileNotFoundError(f"Expected reference file missing: {path}")
        parts.extend([
            "",
            "---",
            "",
            f"<!-- SOURCE: skills/ai-film-drama-creator/{rel} -->",
            "",
            path.read_text(encoding="utf-8").strip(),
        ])
    return "\n".join(parts) + "\n"


def build_cursor_mdc(skill_body: str) -> str:
    # Rewrite relative links to point into skills/ai-film-drama-creator/
    rewritten = skill_body.replace(
        "](./references/", "](../../skills/ai-film-drama-creator/references/"
    ).replace(
        "](./examples/", "](../../skills/ai-film-drama-creator/examples/"
    )
    header = """---
description: AI Film / Short Drama / Comic Drama Virtual Film Crew (AI影视虚拟剧组) — 8 crew roles, 5-gate turnkey SOP, 14 iconic directors' styles & color palettes, and 7-field per-shot prompt specs.
globs:
alwaysApply: false
---

"""
    return header + rewritten


def build_windsurf_rule(skill_body: str) -> str:
    rewritten = skill_body.replace(
        "](./references/", "](../../skills/ai-film-drama-creator/references/"
    ).replace(
        "](./examples/", "](../../skills/ai-film-drama-creator/examples/"
    )
    header = """---
trigger: model_decision
description: Activate when the user wants to learn or produce AI movies (AI电影), AI short dramas (AI短剧), or AI comic dramas (AI漫剧), summon a film crew role, apply a director's visual style/color palette, or write storyboards and prompts.
---

"""
    return header + rewritten


def build_copilot_or_agents(skill_body: str, title_note: str) -> str:
    rewritten = skill_body.replace(
        "](./references/", "](./skills/ai-film-drama-creator/references/"
    ).replace(
        "](./examples/", "](./skills/ai-film-drama-creator/examples/"
    )
    return f"<!-- {title_note} -->\n\n" + rewritten


def generate_all() -> dict[Path, str]:
    skill_body = strip_frontmatter(SKILL_MD.read_text(encoding="utf-8"))
    return {
        ADAPTERS_DIR / "cursor" / "ai-film-drama-creator.mdc": build_cursor_mdc(skill_body),
        ADAPTERS_DIR / "windsurf" / "ai-film-drama-creator.md": build_windsurf_rule(skill_body),
        ADAPTERS_DIR / "copilot" / "copilot-instructions.md": build_copilot_or_agents(
            skill_body, "Copy to .github/copilot-instructions.md for GitHub Copilot"
        ),
        ADAPTERS_DIR / "AGENTS.md": build_copilot_or_agents(
            skill_body, "Universal AGENTS.md / GEMINI.md / CLAUDE.md root rules file"
        ),
        ADAPTERS_DIR / "system-prompt-compact.md": build_compact_prompt(),
        ADAPTERS_DIR / "system-prompt-full.md": build_full_bundle(skill_body),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check cross-agent adapters.")
    parser.add_argument("--check", action="store_true", help="Fail if adapters are out of date.")
    args = parser.parse_args()

    outputs = generate_all()
    stale: list[Path] = []

    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"Generated {path.relative_to(ROOT)} ({len(content):,} chars)")

    if args.check:
        if stale:
            print("Out-of-date adapters detected (run `python3 scripts/build-adapters.py`):")
            for p in stale:
                print(f"  - {p.relative_to(ROOT)}")
            return 1
        print("All adapters are up to date!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
