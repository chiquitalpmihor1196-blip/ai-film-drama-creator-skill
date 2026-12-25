#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="ai-film-drama-creator"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SRC_DIR="${REPO_ROOT}/skills/${SKILL_NAME}"

SCOPE="project"
TARGET_DIR="$(pwd)"
AGENTS=()

usage() {
  cat <<EOF
AI Film / Short Drama / Comic Drama Skill — Universal Installer (macOS / Linux)

Usage:
  ./scripts/install.sh [options] [agent...]

Agents supported:
  agents       Universal .agents/skills/ (Antigravity, Codex, OpenCode, Gemini CLI, etc.)
  claude       Claude Code (.claude/skills/ or ~/.claude/skills/)
  cursor       Cursor (.cursor/skills/ or ~/.cursor/skills/)
  windsurf     Windsurf (.windsurf/skills/ or ~/.codeium/windsurf/skills/)
  copilot      GitHub Copilot (.github/skills/ or ~/.copilot/skills/)
  openclaw     OpenClaw (skills/ or ~/.openclaw/skills/)
  cline        Cline (.cline/skills/ or ~/.cline/skills/)
  antigravity  Antigravity (.agents/skills/ or ~/.gemini/config/skills/)
  all          Install to all major agent paths above

Options:
  -g, --global        Install to user global directory instead of current project
  -d, --dir <path>    Target project directory (default: current working directory)
  -h, --help          Show this help

Examples:
  ./scripts/install.sh agents claude cursor
  ./scripts/install.sh --global all
  ./scripts/install.sh --dir /path/to/my-project antigravity
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    -g|--global)
      SCOPE="global"
      shift
      ;;
    -d|--dir)
      TARGET_DIR="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      AGENTS+=("$1")
      shift
      ;;
  esac
done

if [[ ${#AGENTS[@]} -eq 0 ]]; then
  AGENTS=("agents")
fi

if [[ ! -d "${SRC_DIR}" ]]; then
  echo "Error: Skill directory not found at ${SRC_DIR}" >&2
  exit 1
fi

install_to() {
  local dest="$1"
  local label="$2"
  mkdir -p "$(dirname "${dest}")"
  rm -rf "${dest}"
  cp -R "${SRC_DIR}" "${dest}"
  echo "[OK] Installed for ${label} -> ${dest}"
}

resolve_and_install() {
  local agent="$1"
  if [[ "${SCOPE}" == "global" ]]; then
    case "${agent}" in
      agents)      install_to "${HOME}/.agents/skills/${SKILL_NAME}" "Universal (.agents)" ;;
      antigravity) install_to "${HOME}/.gemini/config/skills/${SKILL_NAME}" "Google Antigravity" ;;
      claude)      install_to "${HOME}/.claude/skills/${SKILL_NAME}" "Claude Code" ;;
      cursor)      install_to "${HOME}/.cursor/skills/${SKILL_NAME}" "Cursor" ;;
      windsurf)    install_to "${HOME}/.codeium/windsurf/skills/${SKILL_NAME}" "Windsurf" ;;
      copilot)     install_to "${HOME}/.copilot/skills/${SKILL_NAME}" "GitHub Copilot" ;;
      openclaw)    install_to "${HOME}/.openclaw/skills/${SKILL_NAME}" "OpenClaw" ;;
      cline)       install_to "${HOME}/.cline/skills/${SKILL_NAME}" "Cline" ;;
      all)
        for a in agents antigravity claude cursor windsurf copilot openclaw cline; do
          resolve_and_install "${a}"
        done
        ;;
      *)
        echo "Unknown agent: ${agent}" >&2
        usage
        exit 1
        ;;
    esac
  else
    case "${agent}" in
      agents)      install_to "${TARGET_DIR}/.agents/skills/${SKILL_NAME}" "Universal (.agents)" ;;
      antigravity) install_to "${TARGET_DIR}/.agents/skills/${SKILL_NAME}" "Google Antigravity" ;;
      claude)      install_to "${TARGET_DIR}/.claude/skills/${SKILL_NAME}" "Claude Code" ;;
      cursor)      install_to "${TARGET_DIR}/.cursor/skills/${SKILL_NAME}" "Cursor" ;;
      windsurf)    install_to "${TARGET_DIR}/.windsurf/skills/${SKILL_NAME}" "Windsurf" ;;
      copilot)     install_to "${TARGET_DIR}/.github/skills/${SKILL_NAME}" "GitHub Copilot" ;;
      openclaw)    install_to "${TARGET_DIR}/skills/${SKILL_NAME}" "OpenClaw" ;;
      cline)       install_to "${TARGET_DIR}/.cline/skills/${SKILL_NAME}" "Cline" ;;
      all)
        for a in agents claude cursor windsurf copilot cline; do
          resolve_and_install "${a}"
        done
        ;;
      *)
        echo "Unknown agent: ${agent}" >&2
        usage
        exit 1
        ;;
    esac
  fi
}

for agent in "${AGENTS[@]}"; do
  resolve_and_install "${agent}"
done

echo ""
echo "Done! Try prompting your agent:"
echo '  "我想做一个古风悬疑反转 AI 漫剧短片"'
