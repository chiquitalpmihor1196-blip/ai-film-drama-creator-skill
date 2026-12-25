# 🎬 AI Film & Drama Creator Skill — Universal Virtual Film Crew

> Turn any AI agent into an **8-role Virtual Film Crew** for producing **AI Movies**, **AI Live-Action Short Dramas**, and **AI Comic Dramas / Motion Comics** — from intake interview to story confirmation, 3-view character & scene turnaround prompts, second-by-second director storyboards, and final editing guidance.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Author](https://img.shields.io/badge/Author-%E6%9D%8E%E8%BD%B6%E5%96%86-000000.svg)](https://chiquitalpmihor1196-blip.github.io/ai-film-drama-creator-skill/)
[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-agentskills.io-green.svg)](https://agentskills.io)
[![Compatible Agents](https://img.shields.io/badge/Works%20With-70%2B%20AI%20Agents-orange.svg)](#-installation-works-across-all-agents)

✍️ **Author & Creator**: **李轶喆** | 🌐 **Live Showcase**: [GitHub Pages](https://chiquitalpmihor1196-blip.github.io/ai-film-drama-creator-skill/) | [中文文档](./README.md) | [English README](./README.en.md)

---

## ✨ What This Skill Does

1. **Strict 5-Gate Turnkey Production Workflow**
   - **Gate 1 — Intake Interview** (Producer + Director): Clarifies target audience persona, format & visual style (comic drama / AI film / short drama + director palette), purpose/platform, and aspect ratio.
   - **Gate 2 — Story & Script Confirmation** (Screenwriter + Director): Generates story bible & scene script; **pauses for user confirmation** before asset extraction.
   - **Gate 3 — Character 3-View & Scene 3-View Asset Prompts** (Art Director + Sound Designer): Extracts every main character and location into consistent 3-view turnaround prompts + voice profiles; **waits for user to generate/upload assets**.
   - **Gate 4 — Director-Logic Storyboard & Mandatory 7-Field Shot Specs**: Every shot includes:
     1. Bound asset references (`@CH-01`, `@SC-01`, `@S0X_lastframe`)
     2. Explicit continuity generation method (`I2V`, `T2V`, `First-Frame`, `Last-Frame`, `First-Last-Frame`, `Multi-Reference`)
     3. Second-by-second character action & scene/lighting transformation (`00:00–00:01`, `00:01–00:03`, ...)
     4. Copy-ready image/video prompts (with anti-BGM / anti-subtitle negative rules)
     5. Character dialogue & performance cue
     6. Voice timbre generation prompt
     7. Ambience + second-accurate SFX + BGM cue prompts
   - **Gate 5 — Post-Production Editing, Grading & QA Guide** (Editor & Colorist + Sound Designer).
2. **8-Role Virtual Film Crew & SOP-01 to SOP-08**
   - Producer, Director, Screenwriter, Art Director, Storyboard Artist, Cinematographer / AI Gen Lead, Sound Designer, and Editor & Colorist — summonable end-to-end or individually, complete with an escalation rollback matrix.
3. **14 Iconic Directors' Visual Styles & Color Palettes (De-Named for Portability)**
   - Wong Kar-wai, Zhang Yimou, Jiang Wen, Diao Yinan / Bi Gan, Tsui Hark, Denis Villeneuve, Christopher Nolan, David Fincher, Wes Anderson, Quentin Tarantino, Makoto Shinkai, Satoshi Kon, Hayao Miyazaki, and Modern Chinese Donghua Aesthetics.
4. **Dissected Infinite-Canvas Workflows (LibTV & Jimeng AI / Dreamina)**
   - Real-world node topologies, expression-derivation layers, frame-retouch loops, 480P draft-first workflows, and localized shot retakes.

---

## 🚀 Installation (Works Across All Agents)

### 1. Universal `npx skills` CLI (70+ Compatible Agents)
Works with **Google Antigravity, Claude Code, OpenAI Codex, Cursor, Windsurf, Gemini CLI, GitHub Copilot, OpenClaw, OpenCode, Cline, Aider, Kilo Code, Augment**, and more:

```bash
npx skills add chiquitalpmihor1196-blip/ai-film-drama-creator-skill
# Or install globally:
npx skills add chiquitalpmihor1196-blip/ai-film-drama-creator-skill -g
```

### 2. Claude Code Plugin Marketplace
```text
/plugin marketplace add chiquitalpmihor1196-blip/ai-film-drama-creator-skill
/plugin install ai-film-drama-creator@ai-film-drama-creator-marketplace
```

### 3. Zero-Dependency Installer Scripts (macOS / Linux / Windows)
```bash
git clone https://github.com/chiquitalpmihor1196-blip/ai-film-drama-creator-skill.git
cd ai-film-drama-creator-skill

# macOS / Linux
./scripts/install.sh --global all

# Windows PowerShell
.\scripts\install.ps1 -Global -Agents all
```

### 4. Rules & No-Code Chat Platforms (GPTs / Claude Projects / Gems / Coze / Dify)
- **Cursor**: Copy `adapters/cursor/ai-film-drama-creator.mdc` → `.cursor/rules/`
- **Windsurf**: Copy `adapters/windsurf/ai-film-drama-creator.md` → `.windsurf/rules/`
- **GitHub Copilot**: Copy `adapters/copilot/copilot-instructions.md` → `.github/copilot-instructions.md`
- **Generic `AGENTS.md` / `GEMINI.md` / `CLAUDE.md`**: Use `adapters/AGENTS.md`
- **ChatGPT GPTs / Claude Projects / Gemini Gems / Coze / Dify**: Paste `adapters/system-prompt-compact.md` as System Instructions and upload `adapters/system-prompt-full.md` as a Knowledge Base file.

---

## 🛠️ Development & Validation

After editing files in `skills/ai-film-drama-creator/`, regenerate adapters and validate spec compliance:

```bash
python3 scripts/build-adapters.py
python3 scripts/validate-skill.py
```

## 📄 License

[MIT License](./LICENSE)
