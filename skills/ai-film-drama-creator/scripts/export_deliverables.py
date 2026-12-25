#!/usr/bin/env python3
"""Export Cinema Studio HTML Storyboard Dashboard, UTF-8 SRT subtitles, Batch Prompt Pack, and NLE Timeline Blueprint."""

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
    w, h, pad_x, pad_y = 760, 140, 42, 22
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
        color = "#ff6b6b" if val >= 9 else ("#f0b429" if val >= 7 else "#58a6ff")
        dots.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}" stroke="#0d1117" stroke-width="2" />'
            f'<text x="{x:.1f}" y="{y - 10:.1f}" fill="#e6edf3" font-size="11" text-anchor="middle">{html.escape(sid)} ({val})</text>'
        )

    return f"""
    <div class="curve-card">
      <div class="curve-title">💓 情绪心电图（Emotional Heartbeat Curve · 1–10 能量曲线）</div>
      <svg viewBox="0 0 {w} {h}" width="100%" height="140" role="img" aria-label="Emotional Heartbeat Curve">
        <defs>
          <linearGradient id="hbGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#ff6b6b" stop-opacity="0.35"/>
            <stop offset="100%" stop-color="#58a6ff" stop-opacity="0.02"/>
          </linearGradient>
        </defs>
        <line x1="{pad_x}" y1="{h - pad_y}" x2="{w - pad_x}" y2="{h - pad_y}" stroke="#30363d" stroke-dasharray="4 4"/>
        <line x1="{pad_x}" y1="{h / 2:.1f}" x2="{w - pad_x}" y2="{h / 2:.1f}" stroke="#21262d" stroke-dasharray="3 3"/>
        <polygon points="{area}" fill="url(#hbGrad)" />
        <polyline points="{poly}" fill="none" stroke="#58a6ff" stroke-width="2.5" stroke-linejoin="round"/>
        {"".join(dots)}
      </svg>
    </div>"""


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
    swatches = "".join(
        f'<span class="swatch" style="background:{esc(c)}" title="{esc(c)}">{esc(c)}</span>'
        for c in palette
    )

    batch_pack = esc(build_batch_prompt_text(project, assets, shots))
    heartbeat_svg = build_emotion_svg(shots)

    nine_grid_html = ""
    if project.get("nine_grid_prompt"):
        nine_grid_html = f"""
        <section>
          <h2>🧩 3×3 九宫格连贯分镜垫图（一图锁死全片光影色调）</h2>
          <div class="card">
            <pre class="prompt-box">{esc(str(project['nine_grid_prompt']))}</pre>
            <button class="copy-btn" onclick="copyPrev(this)">复制九宫格 Prompt</button>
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
        voice_html = f'<div class="meta"><b>🔊 音色锁定：</b>{voice}</div>' if voice else ""
        img_preview = ""
        if afile and (project_root / afile).exists():
            img_preview = f'<img class="thumb" src="../{esc(afile)}" alt="{aname}" />'
        asset_cards.append(f"""
        <div class="card asset-card">
          <div class="card-head">
            <label class="chk"><input type="checkbox" data-key="asset_{aid}" onchange="saveCheck(this)"/> <span>已出图</span></label>
            <span class="badge">{aid}</span><span class="tag">{atype}</span><strong>{aname}</strong>
          </div>
          {img_preview}
          <div class="meta"><b>文件位：</b><code>{esc(afile)}</code></div>
          {voice_html}
          <pre class="prompt-box">{aprompt}</pre>
          <button class="copy-btn" onclick="copyPrev(this)">复制三视图 Prompt</button>
        </div>""")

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
          <div class="sub-label">静帧关键帧 Prompt</div>
          <pre class="prompt-box">{kprompt}</pre>
          <button class="copy-btn" onclick="copyPrev(this)">复制静帧 Prompt</button>""" if kprompt else ""

        shot_cards.append(f"""
        <div class="card shot-card" data-method="{bucket}">
          <div class="card-head">
            <span class="badge accent">{sid}</span>
            <span class="tag">{cursor:.1f}s – {cursor + dur:.1f}s ({dur:.1f}s)</span>
            <span class="tag energy">能级 {energy}/10</span>
            <strong>{spec}</strong>
            <div class="status-group">
              <label class="chk"><input type="checkbox" data-key="kf_{sid}" onchange="saveCheck(this)"/> <span>静帧</span></label>
              <label class="chk"><input type="checkbox" data-key="draft_{sid}" onchange="saveCheck(this)"/> <span>样片</span></label>
              <label class="chk"><input type="checkbox" data-key="hd_{sid}" onchange="saveCheck(this)"/> <span>高清定稿</span></label>
            </div>
          </div>
          <div class="row"><b>1. 调用资产：</b>{bound}</div>
          <div class="row"><b>2. 连戏生成方法：</b><span class="method-pill">{method}</span></div>
          <div class="row"><b>3. 逐秒动态与场景变换：</b><ul class="beats">{beats}</ul></div>
          <div class="row"><b>4. 生成提示词：</b>{kf_block}
            <div class="sub-label">视频动态 Prompt</div>
            <pre class="prompt-box">{vprompt}</pre>
            <button class="copy-btn" onclick="copyPrev(this)">复制视频 Prompt</button>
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

    packaging = project.get("packaging", {})
    pkg_html = ""
    if packaging:
        titles_li = "".join(f"<li>{esc(str(t))}</li>" for t in packaging.get("titles", []))
        cover_p = esc(str(packaging.get("cover_prompt", "")))
        pkg_html = f"""
        <section>
          <h2>🚀 爆款封面与发布包装</h2>
          <div class="card">
            <div class="sub-label">高点击封面图生图 Prompt</div>
            <pre class="prompt-box">{cover_p}</pre>
            <button class="copy-btn" onclick="copyPrev(this)">复制封面 Prompt</button>
            <div class="row" style="margin-top:12px"><b>备选爆款标题：</b><ul class="beats">{titles_li}</ul></div>
          </div>
        </section>"""

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{esc(str(project.get('title', 'AI Storyboard')))} — 虚拟剧组电影级工作台</title>
<style>
  :root {{ --bg:#090d12; --panel:#131922; --border:#27303d; --text:#e6edf3; --muted:#8b949e; --accent:#58a6ff; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; padding:24px; background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"PingFang SC","Microsoft YaHei",sans-serif; line-height:1.55; }}
  .wrap {{ max-width:1240px; margin:0 auto; }}
  header {{ background:linear-gradient(135deg,#131922,#1a2230); border:1px solid var(--border); border-radius:14px; padding:22px 26px; margin-bottom:20px; }}
  .top-bar {{ display:flex; justify-content:space-between; align-items:flex-start; gap:16px; flex-wrap:wrap; }}
  h1 {{ margin:0 0 8px; font-size:24px; }}
  h2 {{ font-size:18px; margin:28px 0 12px; border-left:4px solid var(--accent); padding-left:10px; }}
  .meta-line {{ color:var(--muted); font-size:14px; margin:5px 0; }}
  .swatch {{ display:inline-block; padding:3px 10px; border-radius:999px; font-size:12px; color:#fff; margin-right:6px; border:1px solid rgba(255,255,255,.25); text-shadow:0 1px 2px #000; }}
  .progress-pill {{ background:#1f2d3d; color:#79c0ff; padding:6px 14px; border-radius:999px; font-size:13px; font-weight:600; border:1px solid #2f4b6e; }}
  .curve-card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px 18px; margin-bottom:20px; }}
  .curve-title {{ font-size:13px; color:var(--muted); margin-bottom:6px; font-weight:600; }}
  .toolbar {{ display:flex; gap:8px; flex-wrap:wrap; margin:12px 0 18px; align-items:center; }}
  .pill-btn {{ background:#1b222c; color:var(--text); border:1px solid var(--border); border-radius:999px; padding:6px 14px; font-size:12px; cursor:pointer; }}
  .pill-btn.active,.pill-btn:hover {{ background:#1f6feb; border-color:#1f6feb; color:#fff; }}
  .grid-assets {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(350px,1fr)); gap:16px; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:16px 18px; margin-bottom:16px; }}
  .card-head {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:10px; }}
  .status-group {{ margin-left:auto; display:flex; gap:10px; flex-wrap:wrap; }}
  .chk {{ display:inline-flex; align-items:center; gap:4px; font-size:12px; color:var(--muted); cursor:pointer; }}
  .chk input:checked + span {{ color:#3fb950; font-weight:600; }}
  .thumb {{ width:100%; max-height:220px; object-fit:cover; border-radius:8px; border:1px solid var(--border); margin:8px 0; }}
  .badge {{ background:#238636; color:#fff; padding:2px 8px; border-radius:6px; font-weight:700; font-size:12px; }}
  .badge.accent {{ background:#1f6feb; }}
  .tag {{ background:#1c232d; color:var(--muted); padding:2px 8px; border-radius:6px; font-size:12px; border:1px solid var(--border); }}
  .tag.energy {{ color:#f0b429; border-color:#4d3812; background:#241c0d; }}
  .ref-chip {{ display:inline-block; background:#1f2d3d; color:#79c0ff; padding:1px 8px; border-radius:999px; font-size:12px; margin-right:4px; }}
  .method-pill {{ background:#2b2111; color:#f0b429; padding:2px 8px; border-radius:6px; font-size:13px; }}
  .row {{ margin:8px 0; font-size:14px; }}
  .beats {{ margin:6px 0 0 18px; padding:0; }}
  .beats li {{ margin:3px 0; }}
  .sub-label {{ font-size:12px; color:var(--muted); margin-top:8px; }}
  .prompt-box {{ background:#090d12; border:1px solid var(--border); border-radius:8px; padding:10px 12px; white-space:pre-wrap; font-size:13px; color:#c9d1d9; margin:6px 0; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; }}
  .copy-btn {{ background:#21262d; color:var(--text); border:1px solid var(--border); border-radius:6px; padding:5px 12px; font-size:12px; cursor:pointer; }}
  .copy-btn:hover {{ border-color:var(--accent); color:var(--accent); }}
  .primary-btn {{ background:#238636; color:#fff; border:none; border-radius:8px; padding:8px 14px; font-size:13px; font-weight:600; cursor:pointer; }}
  .primary-btn:hover {{ background:#2ea043; }}
  .grid-2 {{ display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:10px 0; }}
  .mini-box {{ background:#0c1118; border:1px solid var(--border); border-radius:8px; padding:10px 12px; font-size:13px; margin-top:8px; }}
  .mini-box p {{ margin:4px 0 0; color:#c9d1d9; }}
  .meta {{ font-size:12px; color:var(--muted); margin-top:8px; }}
  @media (max-width:700px) {{ .grid-2 {{ grid-template-columns:1fr; }} .status-group {{ margin-left:0; }} }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="top-bar">
      <div>
        <h1>🎬 {esc(str(project.get('title', '未命名作品')))} — 虚拟剧组电影级工作台</h1>
        <div class="meta-line">形态：{esc(str(project.get('format', '')))} ｜ 画幅：{esc(str(project.get('aspect_ratio', '')))} ｜ 导演风格：{esc(str(project.get('director_style', '')))} ｜ 受众：{esc(str(project.get('audience', '')))}</div>
        <div class="meta-line">全局风格锚点：<code>{esc(str(project.get('global_style_anchor', '')))}</code></div>
      </div>
      <div style="display:flex;flex-direction:column;align-items:flex-end;gap:8px;">
        <span id="progressPill" class="progress-pill">生产进度：0%</span>
        <button class="primary-btn" onclick="copyBatch()">📋 一键复制整集投产 Prompt 包</button>
      </div>
    </div>
    <div style="margin-top:12px">{swatches}</div>
  </header>

  {heartbeat_svg}

  <h2>🎨 锁定资产库（人物三视图 / 场景三视图 / 道具）</h2>
  <div class="grid-assets">{"".join(asset_cards)}</div>

  {nine_grid_html}

  <h2>📐 导演逻辑 7 项规范分镜卡（共 {len(shots)} 镜 · 总计 {cursor:.1f}s）</h2>
  <div class="toolbar">
    <span style="font-size:12px;color:var(--muted)">按连戏方法筛选：</span>
    <button class="pill-btn active" onclick="filterShots('all', this)">全部镜头 ({len(shots)})</button>
    <button class="pill-btn" onclick="filterShots('i2v', this)">首帧参考 I2V</button>
    <button class="pill-btn" onclick="filterShots('multi-ref', this)">多图全能参考</button>
    <button class="pill-btn" onclick="filterShots('first-last', this)">首尾帧参考</button>
    <button class="pill-btn" onclick="filterShots('last-frame', this)">尾帧参考/承接</button>
  </div>
  {"".join(shot_cards)}

  {pkg_html}

  <textarea id="batchSource" style="position:absolute;left:-9999px;">{batch_pack}</textarea>
</div>
<script>
const STORE_KEY = "vfc_progress_{proj_key}";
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
  document.getElementById("progressPill").textContent = `生产进度：${{done}}/${{all.length}} (${{pct}}%)`;
}}
function copyPrev(btn) {{
  const pre = btn.previousElementSibling;
  navigator.clipboard.writeText(pre.textContent).then(() => {{
    const old = btn.textContent;
    btn.textContent = "已复制 ✓";
    setTimeout(() => btn.textContent = old, 1400);
  }});
}}
function copyBatch() {{
  const txt = document.getElementById("batchSource").value;
  navigator.clipboard.writeText(txt).then(() => alert("已复制整集全部资产 + 分镜 Prompt 批量包，可直接粘贴到即梦 / LibTV！"));
}}
function filterShots(bucket, btn) {{
  document.querySelectorAll(".pill-btn").forEach(b => b.classList.remove("active"));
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
    parser = argparse.ArgumentParser(description="Export Cinema Studio HTML board, SRT subtitles, Batch Prompt Pack, and NLE timeline blueprint.")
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

    print(f"[OK] Exported Cinema Studio HTML Board : {html_path}")
    print(f"[OK] Exported UTF-8 SRT Subtitles      : {srt_path}")
    print(f"[OK] Exported Timeline Blueprint MD    : {md_path}")
    print(f"[OK] Exported Batch Prompt Pack TXT    : {batch_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
