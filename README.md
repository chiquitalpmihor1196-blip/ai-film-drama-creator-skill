# 🎬 AI Film & Drama Creator Skill — AI 影视虚拟剧组（全智能体通用开源版）

> **一句话说清你想拍什么，AI 立刻拉起一套 8 岗协同的虚拟剧组**：从立项摸底 → 故事确认 → 角色三视图 & 场景三视图提示词 → 导演逻辑逐秒分镜与 7 项规范提示词 → 后期剪辑调色指导，端到端全自动陪跑。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Author](https://img.shields.io/badge/Author-%E6%9D%8E%E8%BD%B6%E5%96%86-000000.svg)](https://chiquitalpmihor1196-blip.github.io/ai-film-drama-creator-skill/)
[![Agent Skills Standard](https://img.shields.io/badge/Agent%20Skills-agentskills.io-green.svg)](https://agentskills.io)
[![Compatible Agents](https://img.shields.io/badge/Works%20With-70%2B%20AI%20Agents-orange.svg)](#-支持的所有智能体与安装方式)
[![Live Showcase](https://img.shields.io/badge/Live%20Website-GitHub%20Pages-0071e3.svg)](https://chiquitalpmihor1196-blip.github.io/ai-film-drama-creator-skill/)

✍️ **作者 / 出品人**：**李轶喆** ｜ 🌐 **在线官网与交互分镜工作台**：[https://chiquitalpmihor1196-blip.github.io/ai-film-drama-creator-skill/](https://chiquitalpmihor1196-blip.github.io/ai-film-drama-creator-skill/) ｜ [中文文档](./README.md) ｜ [English README](./README.en.md)

---

## ✨ 核心亮点

1. **严格 5 关交互式一键制片流（不跳步、不盲抽）**
   * **第 1 关 立项摸底问答**：先问清目标用户画像、画面形态与风格（AI 漫剧 / AI 电影 / AI 真人短剧）、视频用途与平台画幅。
   * **第 2 关 故事生成与确认**：编剧 + 总导演产出故事大纲与分场剧本（去 AI 黑话体检），**必须经你确认通过才继续**。
   * **第 3 关 人物三视图 & 场景三视图资产拆解**：美术指导提取核心角色与场景，输出**人物三视图（+情绪/战损卡）**、**场景三视图（正面/反向/俯视布局）**提示词与角色专属音色卡，**等你生成好图片资产再往下走**。
   * **第 4 关 导演逻辑分镜 + 7 项强制规范提示词**：每一镜严格交付：
     1. 调用资产清单（`@CH-01`、`@SC-01`、`@上镜尾帧`）
     2. 连戏生成方法（图生视频 I2V / 首帧参考 / 尾帧参考 / 首尾帧参考 / 多图全能参考 / 文生视频 T2V）
     3. **精确到每一秒**的人物动作与场景变换（`00:00–00:01`、`00:01–00:03`…）
     4. 可直接复制的静帧/视频 Prompt（带 `@资产` 绑定与前置禁 BGM/禁字幕约束）
     5. 人物台词与表演情绪
     6. 角色音色生成设定（Voice Prompt）
     7. 环境底噪 + 逐秒卡点音效 SFX + BGM 情绪进出提示词
   * **第 5 关 后期剪辑、调色与成片质检指导**：掐头去尾、1.15x 微加速、J-Cut / L-Cut、四层音轨混音 dB、导演色板 LUT 与字幕安全区规范。
2. **8 大虚拟剧组岗位 + SOP-01~08 + 异常打回矩阵**
   * 完整拆分为：**🎬 制片人 · 🎥 总导演 · ✍️ 编剧 · 🎨 美术指导 · 📐 分镜师 · 🎛️ 摄影与生成指导 · 🔊 声音指导 · ✂️ 剪辑与调色师**。
   * 支持**全剧组串联跟拍**，也支持随时**单岗点名呼叫**（如“让美术指导出视觉圣经”、“让分镜师按王家卫风格重写第 2 场”）。
3. **14 位国内外大师导演拍摄风格与色彩美学库（已去人名化）**
   * 收录王家卫、张艺谋、姜文、刁亦男/毕赣、徐克、丹尼斯·维伦纽瓦、诺兰、大卫·芬奇、韦斯·安德森、昆汀、新海诚、今敏、宫崎骏、国漫巅峰派——全部拆解为跨平台可直接复制的物理光学、构图与色值比例锚点词。
4. **实测拆解 LibTV & 即梦 AI 公开爆款画布工作流**
   * 沉淀《长按放下》《过来人》《反相之地》《丧尸清道夫》真实节点拓扑（3 列/6 列画布结构、表情派生层、抽帧回流修图、480P 样片试拍、片段重拍、即梦短剧工作室五步法）。
5. **🌟 独家 4 大特色功能（超越同类开源 Skill 的核心差异化）**
   * **💓 情绪心电图 + 核心镜双导演 A/B 试味**：剧本与分镜自动附 1–10 能量曲线，并对核心 1 镜提供 Cut A / Cut B 双风格预览，零基础小白也能一眼盲选电影感！
   * **🔥 10 大 2026 爆款题材一键配方卡（R01–R10）**：没灵感直接说“推荐个容易爆的”，一键套用中式志怪喜剧、规则怪谈、废土反差、古人开麦 MV、都市打脸爽剧等成熟爆款配方。
   * **🎬 电影级深色交互 HTML 剧组工作台**：零依赖离线脚本一键导出——自带 **SVG 情绪心电图、每镜进度勾选（`localStorage` 持久化）、按连戏方法筛选、3×3 九宫格卡、一键复制整集批量 Prompt 包 + 剪映 UTF-8 `.srt` 字幕**！
   * **📦 开箱即跑完整示范工程**：仓库自带 [`examples/demo-subway-13/`](./examples/demo-subway-13/)，克隆后双击 `05_export/storyboard-board.html` 5 秒体验满血剧组工作台！

---

## 🚀 支持的所有智能体与安装方式

本仓库严格遵循 **Agent Skills 开放标准（[agentskills.io](https://agentskills.io)）**，并提供面向规则系统与无代码对话平台的完整适配包，实现 **全智能体生态覆盖**：

### 方式一：一行命令通用安装（推荐，支持 70+ 智能体）
适用于 **Google Antigravity、Claude Code、OpenAI Codex、Cursor、Windsurf、Gemini CLI、GitHub Copilot、OpenClaw、OpenCode、Cline、Aider、Kilo Code、Augment** 等所有兼容 `npx skills` CLI 的智能体：

```bash
# 安装到当前项目
npx skills add chiquitalpmihor1196-blip/ai-film-drama-creator-skill

# 或安装到全局（所有项目生效）
npx skills add chiquitalpmihor1196-blip/ai-film-drama-creator-skill -g

# 指定某个智能体安装（例如 claude-code / cursor / codex / antigravity）
npx skills add chiquitalpmihor1196-blip/ai-film-drama-creator-skill --skill ai-film-drama-creator -a claude-code
```

### 方式二：Claude Code 原生插件市场安装
仓库内置 `.claude-plugin/plugin.json` 与 `.claude-plugin/marketplace.json`：

```text
/plugin marketplace add chiquitalpmihor1196-blip/ai-film-drama-creator-skill
/plugin install ai-film-drama-creator@ai-film-drama-creator-marketplace
```

### 方式三：本地克隆 + 一键多智能体安装脚本（无需 Node.js）
```bash
git clone https://github.com/chiquitalpmihor1196-blip/ai-film-drama-creator-skill.git
cd ai-film-drama-creator-skill

# macOS / Linux（安装到当前项目或加 -g 安装到全局）
./scripts/install.sh agents claude cursor windsurf
./scripts/install.sh --global all

# Windows PowerShell
.\scripts\install.ps1 -Agents agents,claude,cursor
.\scripts\install.ps1 -Global -Agents all
```

### 方式四：各主流平台规则文件适配（Rules）
| 平台 | 适配文件路径 | 使用方式 |
| :--- | :--- | :--- |
| **Cursor Rules** | `adapters/cursor/ai-film-drama-creator.mdc` | 复制到项目的 `.cursor/rules/` 目录 |
| **Windsurf Rules** | `adapters/windsurf/ai-film-drama-creator.md` | 复制到项目的 `.windsurf/rules/` 目录 |
| **GitHub Copilot** | `adapters/copilot/copilot-instructions.md` | 复制到 `.github/copilot-instructions.md` |
| **通用项目规则** | `adapters/AGENTS.md` | 重命名/合并进项目根目录 `AGENTS.md` / `GEMINI.md` / `CLAUDE.md` |

### 方式五：无代码对话智能体平台（GPTs / 扣子 Coze / Dify / 豆包 / Gems / Kimi / 元宝）
对于无法读取本地目录的网页端与国内智能体平台，直接使用 `adapters/` 下的两个开箱即用文件：
* **系统提示词（System Prompt）**：直接复制粘贴 [`adapters/system-prompt-compact.md`](./adapters/system-prompt-compact.md)（约 3,300 字符，完美适配各类 8K 字符限制的智能体配置框）。
* **完整知识库文档（Knowledge Base）**：直接上传 [`adapters/system-prompt-full.md`](./adapters/system-prompt-full.md)（包含全部 11 份参考手册与示范案例），让你的智能体拥有 100% 满血能力！

---

## 📁 仓库结构

```text
ai-film-drama-creator-skill/
├── skills/
│   └── ai-film-drama-creator/                  # 标准 Agent Skill 核心包（唯一真相源）
│       ├── SKILL.md                            # 5 关主控 SOP + 7 项逐镜规范
│       ├── references/
│       │   ├── viral-recipes-and-signature-craft.md   # 独家：10 大爆款题材配方卡 + 情绪心电图 + 双导演 A/B 试味
│       │   ├── excellence-and-revision-protocol.md    # 一句话默认提案、5维品质拔高、修改级联、看图审片与时间线施工图
│       │   ├── advanced-production-craft.md           # 3×3 九宫格分镜、审核安全转译、冷观众测试与连载记忆
│       │   ├── crew-roles-and-sop.md                  # 8 大剧组岗位职责 + SOP-01~08 + 打回矩阵
│       │   ├── director-styles-and-color-palettes.md  # 14 位大师导演拍摄风格与色板
│       │   ├── canvas-workflows-libtv-jimeng.md       # LibTV & 即梦爆款公开画布拆解
│       │   ├── format-playbooks.md                    # AI 漫剧 / 真人短剧 / AI 电影专项打法
│       │   ├── character-scene-consistency.md         # 角色三视图、场景三视图与一致性工程
│       │   ├── storyboard-and-prompt-guide.md         # 7 项分镜规范、连戏方法与 2026 工具适配
│       │   ├── audio-editing-and-qa.md                # 四层声景、对口型三七法与剪辑去 AI 味
│       │   └── troubleshooting-and-pitfalls.md        # 新手高频翻车 3 步急救与合规避坑
│       ├── scripts/                                   # 可选零依赖离线生产工具链（IDE/CLI 智能体专用）
│       │   ├── init_project.py                        # 一键初始化剧组目录与 project.json
│       │   ├── check_production.py                    # 资产零悬空/7项完整性/审核违禁词/预算预估确定性质检
│       │   └── export_deliverables.py                 # 一键导出交互式 HTML 剧组工作台 + UTF-8 SRT 字幕 + 批量 Prompt 包
│       └── examples/
│           └── sample-mini-project.md                 # 25 秒 AI 漫剧端到端完整交付样例
├── examples/
│   └── demo-subway-13/                                # 📦 开箱即跑完整示范工程（含 HTML 工作台 & 剪映 SRT 字幕）
├── .agents/skills.json                                # Antigravity / 通用 Agent 开箱自动发现清单
├── .claude-plugin/                                    # Claude Code 插件市场清单
├── .clawhub/manifest.json                             # OpenClaw / ClawHub 发行清单
├── adapters/                                          # Cursor / Windsurf / Copilot / AGENTS / GPTs / Coze 适配包
├── scripts/
│   ├── install.sh & install.ps1                # 跨平台一键安装脚本
│   ├── build-adapters.py                       # 一键同步生成全平台适配文件
│   └── validate-skill.py                       # Agent Skills 开放规范与死链校验器
└── .github/workflows/validate.yml              # GitHub Actions 自动化校验 CI
```

---

## 💬 使用示例

安装完成后，只需向你的智能体发送任意一句：

* **一键开拍（触发完整 5 关剧组流程）**：
  > “我想做一个古风悬疑反转 AI 漫剧短片”
* **指定大师导演风格**：
  > “我想做一个王家卫+今敏混搭风格的 60 秒都市怪谈竖屏短剧”
* **单岗点名召唤**：
  > “请美术指导按张艺谋《影》的水墨色板，帮我把这段剧本拆成角色三视图和场景三视图提示词”
* **复刻爆款画布 / 急救排错**：
  > “照着《丧尸清道夫》的 3 列画布结构帮我设计角色表情派生层，并解决我图生视频脸崩的问题”

---

## 🛠️ 贡献与二次开发

修改 `skills/ai-film-drama-creator/` 下的任意内容后，只需运行两条命令即可自动同步全平台适配文件并完成规范校验：

```bash
python3 scripts/build-adapters.py
python3 scripts/validate-skill.py
```

欢迎提交 PR 补充更多导演美学档案、工具适配参数或优秀短剧/漫剧案例！

## 📄 开源协议

本项目基于 [MIT License](./LICENSE) 开源，可自由学习、商用、二次封装与分发。
