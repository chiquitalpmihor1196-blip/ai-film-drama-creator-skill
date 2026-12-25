#!/usr/bin/env python3
"""Export an interactive HTML Storyboard Review Board, UTF-8 SRT subtitles, and NLE Timeline Blueprint from project.json."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path


def format_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    hours, rem = divmod(ms, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def clean_subtitle_line(dialogue: str) -> str:
    text = dialogue.strip()
    if not text or text in ("无", "无台词", "None", "N/A", "-"):
        return ""
    # Extract quoted speech if formatted like: 角色（情绪）：“台词”
    quoted = re.search(r"[“\"](.+?)[”\"]", text)
    if quoted:
        return quoted.group(1).strip()
    # Otherwise strip leading "角色:" prefix
    text = re.sub(r"^[^:：]{1,12}[:：]\s*", "", text)
    return text.strip()


def export_srt(shots: list[dict]) -> str:
    lines: list[str] = []
    cursor = 0.0
    idx = 1
    for shot in shots:
        dur = float(shot.get("duration_sec", 0) or 0)
        sub = clean_subtitle_line(str(shot.get("dialogue", "")))
        if sub and dur > 0:
            start = cursor + min(0.2, dur * 0.1)
            end = max(start + 0.5, cursor + dur - 0.2)
            lines.append(f"{idx}\n{format_srt_time(start)} --> {format_srt_time(end)}\n{sub}\n")
            idx += 1
        cursor += dur
    return "\n".join(lines)


def export_timeline_md(project: dict, shots: list[dict]) -> str:
    rows = [
        f"# 《{project.get('title', '未命名')}》剪映 / PR 时间线轨道施工图",
        "",
        f"- **形态与画幅**：{project.get('format', '')} ｜ {project.get('aspect_ratio', '')}",
        f"- **导演风格**：{project.get('director_style', '')}",
        "",
        "| 成片时间轴 | 镜号 | 视频轨文件与剪辑备注 | 字幕文本 | 声音四轨要点（音色/底噪/SFX/BGM） |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    cursor = 0.0
    for s in shots:
        dur = float(s.get("duration_sec", 0) or 0)
        sid = s.get("id", "")
        sub = clean_subtitle_line(str(s.get("dialogue", ""))) or "—"
        sfx = s.get("sfx_bgm", {})
        audio_summary = " / ".join(
            f"{k}:{v}" for k, v in (
                ("底噪", sfx.get("ambience", "")),
                ("SFX", sfx.get("sfx", "")),
                ("BGM", sfx.get("bgm", "")),
            ) if v
        ) or "—"
        note = s.get("edit_notes", "掐头0.3s去尾0.3s")
        rows.append(
            f"| `{cursor:05.1f}s–{cursor + dur:05.1f}s` | **{sid}** | `03_videos/{sid}_raw.mp4`（{note}） | {sub} | {audio_summary} |"
        )
        cursor += dur
    return "\n".join(rows) + "\n"


def export_html_board(project: dict, assets: list[dict], shots: list[dict]) -> str:
    esc = html.escape
    palette = project.get("color_palette", ["#141E22", "#1A4D3E", "#C82829"])
    swatches = "".join(
        f'<span class="swatch" style="background:{esc(c)}" title="{esc(c)}">{esc(c)}</span>'
        for c in palette
    )

    asset_cards = []
    for a in assets:
        aid = esc(str(a.get("id", "")))
        aname = esc(str(a.get("name", "")))
        atype = esc(str(a.get("type", "")))
        aprompt = esc(str(a.get("prompt", "")))
        afile = esc(str(a.get("file", "")))
        voice = esc(str(a.get("voice_profile", "")))
        voice_html = f'<div class="meta"><b>音色锁定：</b>{voice}</div>' if voice else ""
        asset_cards.append(f"""
        <div class="card asset-card">
          <div class="card-head"><span class="badge">{aid}</span><span class="tag">{atype}</span><strong>{aname}</strong></div>
          <div class="meta"><b>文件位：</b><code>{afile}</code></div>
          {voice_html}
          <pre class="prompt-box">{aprompt}</pre>
          <button class="copy-btn" onclick="copyText(this)">复制三视图 Prompt</button>
        </div>""")

    shot_cards = []
    cursor = 0.0
    for s in shots:
        sid = esc(str(s.get("id", "")))
        dur = float(s.get("duration_sec", 0) or 0)
        spec = esc(str(s.get("shot_spec", "")))
        bound = " ".join(f'<span class="ref-chip">@{esc(str(x).lstrip("@"))}</span>' for x in s.get("assets", []))
        method = esc(str(s.get("method", "")))
        beats = "".join(f"<li>{esc(str(b))}</li>" for b in s.get("timeline_beats", []))
        kprompt = esc(str(s.get("keyframe_prompt", "")))
        vprompt = esc(str(s.get("video_prompt", "")))
        dialogue = esc(str(s.get("dialogue", "无")))
        voice = esc(str(s.get("voice_prompt", "无")))
        sfx = s.get("sfx_bgm", {})
        amb = esc(str(sfx.get("ambience", "—")))
        sfx_txt = esc(str(sfx.get("sfx", "—")))
        bgm = esc(str(sfx.get("bgm", "—")))
        edit_notes = esc(str(s.get("edit_notes", "掐头0.3s去尾0.3s")))

        kf_block = f"""
          <div class="sub-label">静帧关键帧 Prompt</div>
          <pre class="prompt-box">{kprompt}</pre>
          <button class="copy-btn" onclick="copyText(this)">复制静帧 Prompt</button>""" if kprompt else ""

        shot_cards.append(f"""
        <div class="card shot-card">
          <div class="card-head">
            <span class="badge accent">{sid}</span>
            <span class="tag">{cursor:.1f}s – {cursor + dur:.1f}s ({dur:.1f}s)</span>
            <strong>{spec}</strong>
          </div>
          <div class="row"><b>1. 调用资产：</b>{bound}</div>
          <div class="row"><b>2. 连戏生成方法：</b><span class="method-pill">{method}</span></div>
          <div class="row"><b>3. 逐秒动态与场景变换：</b><ul class="beats">{beats}</ul></div>
          <div class="row"><b>4. 生成提示词：</b>{kf_block}
            <div class="sub-label">视频动态 Prompt</div>
            <pre class="prompt-box">{vprompt}</pre>
            <button class="copy-btn" onclick="copyText(this)">复制视频 Prompt</button>
          </div>
          <div class="grid-2">
            <div class="mini-box"><b>5. 人物台词</b><p>{dialogue}</p></div>
            <div class="mini-box"><b>6. 音色生成设定</b><p>{voice}</p></div>
          </div>
          <div class="mini-box">
            <b>7. 音效与配乐生成</b>
            <p><b>底噪：</b>{amb}<br/><b>SFX：</b>{sfx_txt}<br/><b>BGM：</b>{bgm}</p>
          </div>
          <div class="meta"><b>✂️ 剪辑备注：</b>{edit_notes}</div>
        </div>""")
        cursor += dur

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(str(project.get('title', 'AI Storyboard')))} — 虚拟剧组分镜评审看板</title>
<style>
  :root {{ --bg:#0d1117; --panel:#161b22; --border:#30363d; --text:#e6edf3; --muted:#8b949e; --accent:#58a6ff; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; padding:24px; background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif; line-height:1.55; }}
  .wrap {{ max-width:1200px; margin:0 auto; }}
  header {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:20px 24px; margin-bottom:24px; }}
  h1 {{ margin:0 0 8px; font-size:24px; }}
  h2 {{ font-size:18px; margin:28px 0 12px; border-left:4px solid var(--accent); padding-left:10px; }}
  .meta-line {{ color:var(--muted); font-size:14px; margin:6px 0; }}
  .swatch {{ display:inline-block; padding:3px 10px; border-radius:999px; font-size:12px; color:#fff; margin-right:6px; border:1px solid rgba(255,255,255,.25); text-shadow:0 1px 2px #000; }}
  .grid-assets {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(340px,1fr)); gap:16px; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:16px 18px; margin-bottom:16px; }}
  .card-head {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:10px; }}
  .badge {{ background:#238636; color:#fff; padding:2px 8px; border-radius:6px; font-weight:700; font-size:12px; }}
  .badge.accent {{ background:#1f6feb; }}
  .tag {{ background:#21262d; color:var(--muted); padding:2px 8px; border-radius:6px; font-size:12px; border:1px solid var(--border); }}
  .ref-chip {{ display:inline-block; background:#1f2d3d; color:#79c0ff; padding:1px 8px; border-radius:999px; font-size:12px; margin-right:4px; }}
  .method-pill {{ background:#2b2111; color:#f0b429; padding:2px 8px; border-radius:6px; font-size:13px; }}
  .row {{ margin:8px 0; font-size:14px; }}
  .beats {{ margin:6px 0 0 18px; padding:0; }}
  .beats li {{ margin:3px 0; }}
  .sub-label {{ font-size:12px; color:var(--muted); margin-top:8px; }}
  .prompt-box {{ background:#0b0f14; border:1px solid var(--border); border-radius:8px; padding:10px 12px; white-space:pre-wrap; font-size:13px; color:#c9d1d9; margin:6px 0; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; }}
  .copy-btn {{ background:#21262d; color:var(--text); border:1px solid var(--border); border-radius:6px; padding:5px 12px; font-size:12px; cursor:pointer; }}
  .copy-btn:hover {{ border-color:var(--accent); color:var(--accent); }}
  .grid-2 {{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:10px 0; }}
  .mini-box {{ background:#0d1117; border:1px solid var(--border); border-radius:8px; padding:10px 12px; font-size:13px; margin-top:8px; }}
  .mini-box p {{ margin:4px 0 0; color:#c9d1d9; }}
  .meta {{ font-size:12px; color:var(--muted); margin-top:8px; }}
  @media (max-width:700px) {{ .grid-2 {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>🎬 {esc(str(project.get('title', '未命名作品')))} — 虚拟剧组分镜评审看板</h1>
    <div class="meta-line">形态：{esc(str(project.get('format', '')))} ｜ 画幅：{esc(str(project.get('aspect_ratio', '')))} ｜ 导演风格：{esc(str(project.get('director_style', '')))} ｜ 受众：{esc(str(project.get('audience', '')))}</div>
    <div class="meta-line">全局风格锚点：<code>{esc(str(project.get('global_style_anchor', '')))}</code></div>
    <div style="margin-top:10px">{swatches}</div>
  </header>

  <h2>🎨 锁定资产库（人物三视图 / 场景三视图 / 道具）</h2>
  <div class="grid-assets">{"".join(asset_cards)}</div>

  <h2>📐 导演逻辑 7 项规范分镜卡（共 {len(shots)} 镜 · 总计 {cursor:.1f}s）</h2>
  {"".join(shot_cards)}
</div>
<script>
function copyText(btn) {{
  const pre = btn.previousElementSibling;
  navigator.clipboard.writeText(pre.textContent).then(() => {{
    const old = btn.textContent;
    btn.textContent = "已复制 ✓";
    setTimeout(() => btn.textContent = old, 1400);
  }});
}}
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Export HTML storyboard board, SRT subtitles, and NLE timeline blueprint.")
    parser.add_argument("project_json", help="Path to 00_docs/project.json")
    parser.add_argument("--out-dir", help="Output directory (default: sibling 05_export/)")
    args = parser.parse_args()

    proj_path = Path(args.project_json).resolve()
    data = json.loads(proj_path.read_text(encoding="utf-8"))
    project = data.get("project", {})
    assets = data.get("assets", [])
    shots = data.get("shots", [])

    out_dir = Path(args.out_dir).resolve() if args.out_dir else proj_path.parent.parent / "05_export"
    out_dir.mkdir(parents=True, exist_ok=True)

    html_path = out_dir / "storyboard-board.html"
    srt_path = out_dir / "subtitles.srt"
    md_path = out_dir / "timeline-blueprint.md"

    html_path.write_text(export_html_board(project, assets, shots), encoding="utf-8")
    srt_path.write_text(export_srt(shots), encoding="utf-8")
    md_path.write_text(export_timeline_md(project, shots), encoding="utf-8")

    print(f"[OK] Exported HTML Storyboard Board : {html_path}")
    print(f"[OK] Exported UTF-8 SRT Subtitles   : {srt_path}")
    print(f"[OK] Exported Timeline Blueprint MD : {md_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
