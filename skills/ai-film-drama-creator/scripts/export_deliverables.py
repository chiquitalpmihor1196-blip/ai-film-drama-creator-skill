#!/usr/bin/env python3
"""Export Apple-Pro-style Cinema Studio HTML Workbench, UTF-8 SRT subtitles, Batch Prompt Pack, and NLE Timeline Blueprint."""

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
    quoted = re.search(r"[“\"](.+?)[”\"]", text)
    if quoted:
        return quoted.group(1).strip()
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
        f"- **受众与用途**：{project.get('audience', '')} ｜ {project.get('purpose', '')}",
        "",
        "| 成片时间轴 | 镜号 | 情绪能级 | 视频轨文件与剪辑备注 | 字幕文本 | 声音四轨要点（底噪/SFX/BGM） |",
        "| :--- | :--- | :---: | :--- | :--- | :--- |",
    ]
    cursor = 0.0
    for s in shots:
        dur = float(s.get("duration_sec", 0) or 0)
        sid = s.get("id", "")
        energy = s.get("emotion_score", 6)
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
            f"| `{cursor:05.1f}s–{cursor + dur:05.1f}s` | **{sid}** | `{energy}/10` | `03_videos/{sid}_raw.mp4`（{note}） | {sub} | {audio_summary} |"
        )
        cursor += dur

    packaging = project.get("packaging", {})
    if packaging:
        rows.extend([
            "",
            "## 爆款发布包装",
            f"- **封面图 Prompt**：{packaging.get('cover_prompt', '—')}",
            "- **备选标题**：",
        ])
        for t in packaging.get("titles", []):
            rows.append(f"  - {t}")
    return "\n".join(rows) + "\n"


def build_batch_prompt_text(project: dict, assets: list[dict], shots: list[dict]) -> str:
    lines = [
        f"=== 《{project.get('title', '未命名')}》全剧组一键投产 Prompt 批量包 ===",
        f"全局风格锚点：{project.get('global_style_anchor', '')}",
        "",
        "--- [1] 角色与场景三视图资产 Prompt ---",
    ]
    for a in assets:
        lines.append(f"[{a.get('id')}] {a.get('name')}: {a.get('prompt', '')}")
    if project.get("nine_grid_prompt"):
        lines.extend(["", "--- [2] 3×3 九宫格连贯分镜垫图 Prompt ---", project["nine_grid_prompt"]])
    lines.extend(["", "--- [3] 逐镜视频生成 Prompt（可直接粘贴至即梦 / LibTV） ---"])
    for s in shots:
        refs = " ".join(f"@{str(x).lstrip('@')}" for x in s.get("assets", []))
        lines.append(f"\n[{s.get('id')} | {s.get('duration_sec')}s | {s.get('method')}] 资产: {refs}")
        if s.get("keyframe_prompt"):
            lines.append(f"  静帧: {s['keyframe_prompt']}")
        lines.append(f"  视频: {s.get('video_prompt', '')}")
        lines.append(f"  台词: {s.get('dialogue', '无')} | 音色: {s.get('voice_prompt', '无')}")
    return "\n".join(lines)


def build_emotion_svg(shots: list[dict]) -> str:
    if not shots:
        return ""
    w, h, pad_x, pad_y = 820, 148, 46, 24
    n = len(shots)
    step = (w - 2 * pad_x) / max(1, n - 1)
    pts: list[tuple[float, float, str, int]] = []
    for i, s in enumerate(shots):
        val = max(1, min(10, int(s.get("emotion_score", 6))))
        x = pad_x + i * step if n > 1 else w / 2
        y = h - pad_y - ((val - 1) / 9.0) * (h - 2 * pad_y)
        pts.append((x, y, str(s.get("id", f"S{i+1:02d}")), val))

    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in pts)
    area = f"{pts[0][0]:.1f},{h - pad_y} " + poly + f" {pts[-1][0]:.1f},{h - pad_y}"
    dots = []
    for x, y, sid, val in pts:
        color = "#ff453a" if val >= 9 else ("#ff9f0a" if val >= 7 else "#f5f5f7")
        dots.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{color}" stroke="#0b0b0d" stroke-width="2" />'
            f'<text x="{x:.1f}" y="{y - 11:.1f}" fill="#d1d1d6" font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="11" text-anchor="middle">{html.escape(sid)} · {val}</text>'
        )

    return f"""
    <section class="panel wave-panel">
      <div class="panel-kicker">EMOTIONAL HEARTBEAT CURVE · 01–10 TELEMETRY</div>
      <svg viewBox="0 0 {w} {h}" width="100%" height="148" role="img" aria-label="Emotional Heartbeat Curve">
        <defs>
          <linearGradient id="hbGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#ff9f0a" stop-opacity="0.28"/>
            <stop offset="100%" stop-color="#ffffff" stop-opacity="0.01"/>
          </linearGradient>
        </defs>
        <line x1="{pad_x}" y1="{h - pad_y}" x2="{w - pad_x}" y2="{h - pad_y}" stroke="rgba(255,255,255,0.12)" stroke-dasharray="3 4"/>
        <line x1="{pad_x}" y1="{h / 2:.1f}" x2="{w - pad_x}" y2="{h / 2:.1f}" stroke="rgba(255,255,255,0.06)" stroke-dasharray="3 4"/>
        <polygon points="{area}" fill="url(#hbGrad)" />
        <polyline points="{poly}" fill="none" stroke="#f5f5f7" stroke-width="2" stroke-linejoin="round"/>
        {"".join(dots)}
      </svg>
    </section>"""


def method_bucket(method: str) -> str:
    m = method.lower()
    if "首尾帧" in method or "first-last" in m:
        return "first-last"
    if "尾帧" in method or "last-frame" in m:
        return "last-frame"
    if "多图" in method or "全能参考" in method or "multi" in m:
        return "multi-ref"
    if "文生视频" in method or "t2v" in m:
        return "t2v"
    return "i2v"


def export_html_board(project: dict, assets: list[dict], shots: list[dict], project_root: Path) -> str:
    esc = html.escape
    proj_key = re.sub(r"[^a-zA-Z0-9_-]+", "_", str(project.get("title", "drama")))
    palette = project.get("color_palette", ["#141E22", "#1A4D3E", "#C82829"])
    lut_strip = "".join(f'<span style="background:{esc(c)}"></span>' for c in palette)
    swatches = "".join(
        f'<span class="hex-chip"><i style="background:{esc(c)}"></i>{esc(c)}</span>'
        for c in palette
    )

    batch_pack = esc(build_batch_prompt_text(project, assets, shots))
    heartbeat_svg = build_emotion_svg(shots)

    nine_grid_html = ""
    if project.get("nine_grid_prompt"):
        nine_grid_html = f"""
        <section class="sec">
          <div class="sec-head">
            <span class="sec-code">CONTACT SHEET · 3×3</span>
            <h2>九宫格连贯分镜垫图</h2>
          </div>
          <div class="panel">
            <pre class="code-box">{esc(str(project['nine_grid_prompt']))}</pre>
            <div class="btn-row"><button class="pill-action" onclick="copyPrev(this)">复制九宫格 Prompt</button></div>
          </div>
        </section>"""

    asset_cards = []
    for a in assets:
        aid = esc(str(a.get("id", "")))
        aname = esc(str(a.get("name", "")))
        atype = esc(str(a.get("type", "")))
        aprompt = esc(str(a.get("prompt", "")))
        afile = str(a.get("file", ""))
        voice = esc(str(a.get("voice_profile", "")))
        voice_html = f'<div class="meta-row"><span>VOICE LOCK</span>{voice}</div>' if voice else ""
        img_preview = ""
        if afile and (project_root / afile).exists():
            img_preview = f'<img class="thumb" src="../{esc(afile)}" alt="{aname}" />'
        asset_cards.append(f"""
        <article class="panel asset-card">
          <div class="card-top">
            <div class="id-wrap">
              <span class="code-badge">{aid}</span>
              <span class="type-label">{atype}</span>
            </div>
            <label class="chk"><input type="checkbox" data-key="asset_{aid}" onchange="saveCheck(this)"/> <span>已出图</span></label>
          </div>
          <h3 class="card-title">{aname}</h3>
          {img_preview}
          <div class="meta-row"><span>ASSET PATH</span><code>{esc(afile)}</code></div>
          {voice_html}
          <pre class="code-box">{aprompt}</pre>
          <div class="btn-row"><button class="pill-action" onclick="copyPrev(this)">复制三视图 Prompt</button></div>
        </article>""")

    shot_cards = []
    cursor = 0.0
    for s in shots:
        sid = esc(str(s.get("id", "")))
        dur = float(s.get("duration_sec", 0) or 0)
        spec = esc(str(s.get("shot_spec", "")))
        energy = int(s.get("emotion_score", 6))
        bound = " ".join(f'<span class="ref-chip">@{esc(str(x).lstrip("@"))}</span>' for x in s.get("assets", []))
        method_raw = str(s.get("method", ""))
        bucket = method_bucket(method_raw)
        method = esc(method_raw)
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
          <div class="sub-kicker">KEYFRAME PROMPT</div>
          <pre class="code-box">{kprompt}</pre>
          <div class="btn-row"><button class="pill-action" onclick="copyPrev(this)">复制静帧 Prompt</button></div>""" if kprompt else ""

        shot_cards.append(f"""
        <article class="panel shot-card" data-method="{bucket}">
          <div class="shot-head">
            <div class="id-wrap">
              <span class="code-badge accent">{sid}</span>
              <span class="tc-chip">{cursor:04.1f}s – {cursor + dur:04.1f}s · {dur:.1f}s</span>
              <span class="tc-chip energy">ENERGY {energy}/10</span>
            </div>
            <div class="status-group">
              <label class="chk"><input type="checkbox" data-key="kf_{sid}" onchange="saveCheck(this)"/> <span>静帧</span></label>
              <label class="chk"><input type="checkbox" data-key="draft_{sid}" onchange="saveCheck(this)"/> <span>样片</span></label>
              <label class="chk"><input type="checkbox" data-key="hd_{sid}" onchange="saveCheck(this)"/> <span>高清定稿</span></label>
            </div>
          </div>
          <h3 class="shot-title">{spec}</h3>

          <div class="spec-grid">
            <div class="spec-cell">
              <div class="sub-kicker">01 · BOUND ASSETS</div>
              <div class="chip-wrap">{bound}</div>
            </div>
            <div class="spec-cell">
              <div class="sub-kicker">02 · CONTINUITY METHOD</div>
              <div class="method-text">{method}</div>
            </div>
          </div>

          <div class="block">
            <div class="sub-kicker">03 · SECOND-BY-SECOND ACTION &amp; SCENE CHANGE</div>
            <ul class="beats">{beats}</ul>
          </div>

          <div class="block">
            <div class="sub-kicker">04 · GENERATION PROMPTS</div>
            {kf_block}
            <div class="sub-kicker" style="margin-top:12px;">VIDEO MOTION PROMPT</div>
            <pre class="code-box">{vprompt}</pre>
            <div class="btn-row"><button class="pill-action primary" onclick="copyPrev(this)">复制视频 Prompt</button></div>
          </div>

          <div class="spec-grid">
            <div class="spec-cell">
              <div class="sub-kicker">05 · DIALOGUE &amp; PERFORMANCE</div>
              <p class="cell-text">{dialogue}</p>
            </div>
            <div class="spec-cell">
              <div class="sub-kicker">06 · VOICE TIMBRE SPEC</div>
              <p class="cell-text">{voice}</p>
            </div>
          </div>

          <div class="spec-cell" style="margin-top:10px;">
            <div class="sub-kicker">07 · AMBIENCE / SFX / BGM</div>
            <p class="cell-text"><b>底噪：</b>{amb}<br/><b>SFX：</b>{sfx_txt}<br/><b>BGM：</b>{bgm}</p>
          </div>

          <div class="edit-foot"><span>EDIT NOTE</span>{edit_notes}</div>
        </article>""")
        cursor += dur

    packaging = project.get("packaging", {})
    pkg_html = ""
    if packaging:
        titles_li = "".join(f"<li>{esc(str(t))}</li>" for t in packaging.get("titles", []))
        cover_p = esc(str(packaging.get("cover_prompt", "")))
        pkg_html = f"""
        <section class="sec">
          <div class="sec-head">
            <span class="sec-code">RELEASE PACKAGING</span>
            <h2>高点击封面与爆款标题</h2>
          </div>
          <div class="panel">
            <div class="sub-kicker">COVER IMAGE PROMPT</div>
            <pre class="code-box">{cover_p}</pre>
            <div class="btn-row"><button class="pill-action" onclick="copyPrev(this)">复制封面 Prompt</button></div>
            <div class="sub-kicker" style="margin-top:16px;">TITLE CANDIDATES</div>
            <ul class="beats">{titles_li}</ul>
          </div>
        </section>"""

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<meta name="theme-color" content="#000000" />
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23111113'/%3E%3Ccircle cx='16' cy='16' r='7' fill='none' stroke='%23f5f5f7' stroke-width='2.2'/%3E%3Ccircle cx='16' cy='16' r='2.4' fill='%230a84ff'/%3E%3C/svg%3E" />
<title>{esc(str(project.get('title', 'AI Storyboard')))} — 虚拟剧组 Pro 工作台</title>
<style>
  :root {{
    --bg: #000000;
    --panel: #111113;
    --panel-2: #18181b;
    --hairline: rgba(255, 255, 255, 0.1);
    --hairline-strong: rgba(255, 255, 255, 0.18);
    --ink: #f5f5f7;
    --muted: #a1a1a6;
    --dim: #6e6e73;
    --blue: #0a84ff;
    --amber: #ff9f0a;
    --green: #30d158;
    --font-sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    --font-mono: "SF Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
  }}
  * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
  html, body {{
    margin: 0; background: var(--bg); color: var(--ink);
    font-family: var(--font-sans); line-height: 1.55;
    -webkit-font-smoothing: antialiased; overflow-x: hidden;
  }}
  a {{ color: inherit; text-decoration: none; }}
  button {{ font-family: inherit; }}

  .topbar {{
    position: sticky; top: 0; z-index: 60;
    background: rgba(0, 0, 0, 0.78);
    backdrop-filter: saturate(180%) blur(20px);
    -webkit-backdrop-filter: saturate(180%) blur(20px);
    border-bottom: 1px solid var(--hairline);
    padding-top: env(safe-area-inset-top);
  }}
  .topbar-inner {{
    max-width: 1120px; margin: 0 auto; min-height: 52px; padding: 8px 20px;
    display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  }}
  .back-link {{
    display: inline-flex; align-items: center; gap: 6px;
    font-size: 13px; color: var(--muted); transition: color .2s ease;
  }}
  .back-link:hover {{ color: #fff; }}
  .topbar-right {{ display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }}
  .progress-pill {{
    font-family: var(--font-mono); font-size: 11.5px; color: var(--ink);
    padding: 5px 12px; border-radius: 999px;
    background: #1c1c1e; border: 1px solid var(--hairline-strong);
  }}
  .btn-blue {{
    min-height: 34px; padding: 0 14px; border-radius: 999px;
    background: var(--blue); color: #fff; border: none;
    font-size: 12.5px; font-weight: 500; cursor: pointer;
    transition: opacity .2s ease;
  }}
  .btn-blue:hover {{ opacity: 0.88; }}

  .wrap {{ max-width: 1120px; margin: 0 auto; padding: 28px 20px calc(56px + env(safe-area-inset-bottom)); }}

  .hero-panel {{
    background: linear-gradient(180deg, #161618 0%, #101012 100%);
    border: 1px solid var(--hairline); border-radius: 22px;
    overflow: hidden; margin-bottom: 18px;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.1);
  }}
  .lut-bar {{ display: flex; height: 6px; width: 100%; }}
  .lut-bar span {{ flex: 1; }}
  .hero-body {{ padding: clamp(20px, 3vw, 30px); }}
  .panel-kicker {{
    font-family: var(--font-mono); font-size: 10.5px; letter-spacing: 0.14em;
    color: var(--amber); text-transform: uppercase; margin-bottom: 8px;
  }}
  h1 {{ margin: 0 0 10px; font-size: clamp(24px, 3.6vw, 36px); font-weight: 700; letter-spacing: -0.03em; line-height: 1.12; }}
  .meta-line {{ font-size: 13.5px; color: var(--muted); margin: 4px 0; }}
  .anchor-line {{
    margin-top: 12px; padding: 10px 14px; border-radius: 10px;
    background: #09090b; border: 1px solid var(--hairline);
    font-family: var(--font-mono); font-size: 12px; color: #d1d1d6;
  }}
  .swatches {{ display: flex; gap: 10px; flex-wrap: wrap; margin-top: 14px; }}
  .hex-chip {{
    display: inline-flex; align-items: center; gap: 6px;
    font-family: var(--font-mono); font-size: 11.5px; color: var(--muted);
    padding: 4px 10px; border-radius: 999px; background: #0c0c0e; border: 1px solid var(--hairline);
  }}
  .hex-chip i {{ width: 9px; height: 9px; border-radius: 50%; display: inline-block; }}

  .sec {{ margin-top: 34px; }}
  .sec-head {{ margin-bottom: 14px; }}
  .sec-code {{
    display: block; font-family: var(--font-mono); font-size: 10.5px;
    letter-spacing: 0.12em; color: var(--dim); text-transform: uppercase; margin-bottom: 4px;
  }}
  h2 {{ margin: 0; font-size: clamp(20px, 2.5vw, 24px); font-weight: 600; letter-spacing: -0.025em; }}

  .panel {{
    background: var(--panel); border: 1px solid var(--hairline);
    border-radius: 18px; padding: 18px 20px; margin-bottom: 14px;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
  }}
  .wave-panel {{ padding: 16px 20px 10px; }}

  .grid-assets {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 14px; }}
  .card-top, .shot-head {{
    display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
    margin-bottom: 10px;
  }}
  .id-wrap {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
  .code-badge {{
    font-family: var(--font-mono); font-size: 11.5px; font-weight: 600;
    padding: 3px 9px; border-radius: 6px; background: #2c2c2e; color: #fff;
  }}
  .code-badge.accent {{ background: var(--blue); }}
  .type-label, .tc-chip {{
    font-family: var(--font-mono); font-size: 11px; color: var(--muted);
    padding: 3px 8px; border-radius: 6px; background: #0a0a0c; border: 1px solid var(--hairline);
  }}
  .tc-chip.energy {{ color: var(--amber); border-color: rgba(255, 159, 10, 0.35); }}
  .card-title, .shot-title {{ margin: 0 0 10px; font-size: 17px; font-weight: 600; letter-spacing: -0.015em; }}

  .status-group {{ display: flex; gap: 12px; flex-wrap: wrap; }}
  .chk {{ display: inline-flex; align-items: center; gap: 5px; font-size: 12.5px; color: var(--muted); cursor: pointer; min-height: 32px; }}
  .chk input {{ accent-color: var(--green); width: 15px; height: 15px; }}
  .chk input:checked + span {{ color: var(--green); font-weight: 500; }}

  .thumb {{ width: 100%; max-height: 220px; object-fit: cover; border-radius: 10px; border: 1px solid var(--hairline); margin: 8px 0; }}
  .meta-row {{ font-size: 12.5px; color: var(--muted); margin: 6px 0; }}
  .meta-row span {{
    font-family: var(--font-mono); font-size: 10px; letter-spacing: 0.08em;
    color: var(--dim); margin-right: 8px;
  }}

  .toolbar {{
    display: flex; gap: 6px; margin: 14px 0 18px;
    overflow-x: auto; -webkit-overflow-scrolling: touch; scrollbar-width: none; padding-bottom: 4px;
  }}
  .toolbar::-webkit-scrollbar {{ display: none; }}
  .filter-pill {{
    flex: 0 0 auto; min-height: 36px; padding: 0 14px; border-radius: 999px;
    background: #1c1c1e; color: var(--muted); border: 1px solid var(--hairline);
    font-size: 12.5px; font-weight: 500; cursor: pointer; white-space: nowrap;
  }}
  .filter-pill.active {{ background: #f5f5f7; color: #000; border-color: #f5f5f7; }}

  .spec-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 10px 0; }}
  .spec-cell {{
    background: #0a0a0c; border: 1px solid var(--hairline); border-radius: 12px; padding: 12px 14px;
  }}
  .sub-kicker {{
    font-family: var(--font-mono); font-size: 10px; letter-spacing: 0.1em;
    color: var(--dim); text-transform: uppercase; margin-bottom: 6px;
  }}
  .chip-wrap {{ display: flex; gap: 6px; flex-wrap: wrap; }}
  .ref-chip {{
    font-family: var(--font-mono); font-size: 11.5px; color: #64d2ff;
    padding: 2px 9px; border-radius: 999px; background: rgba(100, 210, 255, 0.1);
    border: 1px solid rgba(100, 210, 255, 0.25);
  }}
  .method-text {{ font-size: 13.5px; color: var(--amber); }}
  .block {{ margin: 14px 0; }}
  .beats {{ margin: 4px 0 0 18px; padding: 0; font-size: 13.5px; color: #d1d1d6; }}
  .beats li {{ margin: 4px 0; }}
  .cell-text {{ margin: 0; font-size: 13.5px; color: #d1d1d6; }}

  .code-box {{
    margin: 0; padding: 12px 14px; border-radius: 10px;
    background: #070709; border: 1px solid var(--hairline);
    font-family: var(--font-mono); font-size: 12.5px; color: #e5e5ea;
    white-space: pre-wrap; word-break: break-word; line-height: 1.6;
  }}
  .btn-row {{ margin-top: 8px; display: flex; justify-content: flex-end; }}
  .pill-action {{
    min-height: 36px; padding: 0 14px; border-radius: 999px;
    background: #2c2c2e; color: #fff; border: 1px solid var(--hairline-strong);
    font-size: 12px; font-weight: 500; cursor: pointer;
    transition: background .15s ease;
  }}
  .pill-action:hover {{ background: #3a3a3c; }}
  .pill-action.primary {{ background: var(--blue); border-color: var(--blue); }}

  .edit-foot {{
    margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--hairline);
    font-size: 12.5px; color: var(--muted);
  }}
  .edit-foot span {{
    font-family: var(--font-mono); font-size: 10px; letter-spacing: 0.1em;
    color: var(--dim); margin-right: 8px;
  }}

  .toast {{
    position: fixed; left: 50%; bottom: calc(22px + env(safe-area-inset-bottom));
    transform: translate(-50%, 16px); z-index: 200;
    background: rgba(245, 245, 247, 0.94); color: #000;
    padding: 10px 18px; border-radius: 999px; font-size: 13px; font-weight: 600;
    opacity: 0; pointer-events: none; transition: opacity .22s ease, transform .22s ease;
  }}
  .toast.show {{ opacity: 1; transform: translate(-50%, 0); }}

  @media (max-width: 720px) {{
    .wrap {{ padding: 18px 14px calc(48px + env(safe-area-inset-bottom)); }}
    .topbar-inner {{ padding: 8px 14px; }}
    .grid-assets {{ grid-template-columns: 1fr; }}
    .spec-grid {{ grid-template-columns: 1fr; }}
    .btn-row {{ justify-content: stretch; }}
    .pill-action {{ width: 100%; min-height: 42px; }}
  }}
</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="back-link" href="./index.html">‹ 返回官网</a>
    <div class="topbar-right">
      <span id="progressPill" class="progress-pill">0%</span>
      <button class="btn-blue" onclick="copyBatch()">复制整集批量 Prompt</button>
    </div>
  </div>
</header>

<main class="wrap">
  <section class="hero-panel">
    <div class="lut-bar">{lut_strip}</div>
    <div class="hero-body">
      <div class="panel-kicker">VIRTUAL FILM CREW · PRO WORKBENCH · BY 李轶喆</div>
      <h1>{esc(str(project.get('title', '未命名作品')))}</h1>
      <div class="meta-line">{esc(str(project.get('format', '')))} ｜ {esc(str(project.get('aspect_ratio', '')))} ｜ 导演风格：{esc(str(project.get('director_style', '')))}</div>
      <div class="meta-line">目标受众：{esc(str(project.get('audience', '')))}</div>
      <div class="anchor-line">{esc(str(project.get('global_style_anchor', '')))}</div>
      <div class="swatches">{swatches}</div>
    </div>
  </section>

  {heartbeat_svg}

  <section class="sec">
    <div class="sec-head">
      <span class="sec-code">ASSET CANON · {len(assets)} ITEMS</span>
      <h2>锁定资产库（三视图与派生状态）</h2>
    </div>
    <div class="grid-assets">{"".join(asset_cards)}</div>
  </section>

  {nine_grid_html}

  <section class="sec">
    <div class="sec-head">
      <span class="sec-code">SHOT SPECIFICATION · {len(shots)} SHOTS · {cursor:.1f}S</span>
      <h2>导演逻辑七项规范分镜卡</h2>
    </div>
    <div class="toolbar" role="tablist" aria-label="按连戏方法筛选">
      <button class="filter-pill active" onclick="filterShots('all', this)">全部镜头 ({len(shots)})</button>
      <button class="filter-pill" onclick="filterShots('i2v', this)">首帧参考 I2V</button>
      <button class="filter-pill" onclick="filterShots('multi-ref', this)">多图全能参考</button>
      <button class="filter-pill" onclick="filterShots('first-last', this)">首尾帧参考</button>
      <button class="filter-pill" onclick="filterShots('last-frame', this)">尾帧参考 / 承接</button>
    </div>
    {"".join(shot_cards)}
  </section>

  {pkg_html}

  <footer style="margin-top:44px;padding-top:20px;border-top:1px solid var(--hairline);display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-family:var(--font-mono);font-size:11px;color:var(--dim);">
    <span>DESIGNED &amp; AUTHORED BY 李轶喆 · AI FILM CREATOR PRO</span>
    <span><a href="./index.html" style="color:var(--muted);">返回官网</a> · MIT OPEN SOURCE</span>
  </footer>

  <textarea id="batchSource" style="position:absolute;left:-9999px;">{batch_pack}</textarea>
</main>

<div id="toast" class="toast" role="status" aria-live="polite"></div>

<script>
const STORE_KEY = "vfc_pro_progress_{proj_key}";
function showToast(msg) {{
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.classList.add("show");
  clearTimeout(window.__t);
  window.__t = setTimeout(() => t.classList.remove("show"), 1600);
}}
function loadChecks() {{
  try {{
    const state = JSON.parse(localStorage.getItem(STORE_KEY) || "{{}}");
    document.querySelectorAll('input[type="checkbox"][data-key]').forEach(cb => {{
      if (state[cb.dataset.key]) cb.checked = true;
    }});
  }} catch (e) {{}}
  updateProgress();
}}
function saveCheck(cb) {{
  try {{
    const state = JSON.parse(localStorage.getItem(STORE_KEY) || "{{}}");
    state[cb.dataset.key] = cb.checked;
    localStorage.setItem(STORE_KEY, JSON.stringify(state));
  }} catch (e) {{}}
  updateProgress();
}}
function updateProgress() {{
  const all = document.querySelectorAll('input[type="checkbox"][data-key]');
  const done = Array.from(all).filter(c => c.checked).length;
  const pct = all.length ? Math.round((done / all.length) * 100) : 0;
  document.getElementById("progressPill").textContent = `${{done}}/${{all.length}} · ${{pct}}%`;
}}
function copyPrev(btn) {{
  const pre = btn.parentElement.previousElementSibling;
  navigator.clipboard.writeText(pre.textContent).then(() => showToast("已复制到剪贴板"));
}}
function copyBatch() {{
  const txt = document.getElementById("batchSource").value;
  navigator.clipboard.writeText(txt).then(() => showToast("已复制整集投产 Prompt 批量包"));
}}
function filterShots(bucket, btn) {{
  document.querySelectorAll(".filter-pill").forEach(b => b.classList.remove("active"));
  btn.classList.add("active");
  document.querySelectorAll(".shot-card").forEach(card => {{
    card.style.display = (bucket === "all" || card.dataset.method === bucket) ? "block" : "none";
  }});
}}
loadChecks();
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Apple-Pro HTML Workbench, SRT subtitles, Batch Prompt Pack, and NLE timeline blueprint.")
    parser.add_argument("project_json", help="Path to 00_docs/project.json")
    parser.add_argument("--out-dir", help="Output directory (default: sibling 05_export/)")
    args = parser.parse_args()

    proj_path = Path(args.project_json).resolve()
    data = json.loads(proj_path.read_text(encoding="utf-8"))
    project = data.get("project", {})
    assets = data.get("assets", [])
    shots = data.get("shots", [])

    project_root = proj_path.parent.parent
    out_dir = Path(args.out_dir).resolve() if args.out_dir else project_root / "05_export"
    out_dir.mkdir(parents=True, exist_ok=True)

    html_path = out_dir / "storyboard-board.html"
    srt_path = out_dir / "subtitles.srt"
    md_path = out_dir / "timeline-blueprint.md"
    batch_path = out_dir / "batch-prompts.txt"

    html_path.write_text(export_html_board(project, assets, shots, project_root), encoding="utf-8")
    srt_path.write_text(export_srt(shots), encoding="utf-8")
    md_path.write_text(export_timeline_md(project, shots), encoding="utf-8")
    batch_path.write_text(build_batch_prompt_text(project, assets, shots) + "\n", encoding="utf-8")

    print(f"[OK] Exported Apple-Pro HTML Workbench : {html_path}")
    print(f"[OK] Exported UTF-8 SRT Subtitles      : {srt_path}")
    print(f"[OK] Exported Timeline Blueprint MD    : {md_path}")
    print(f"[OK] Exported Batch Prompt Pack TXT    : {batch_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
