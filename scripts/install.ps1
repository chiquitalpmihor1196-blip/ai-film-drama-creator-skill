param(
    [switch]$Global,
    [string]$Dir = (Get-Location).Path,
    [string[]]$Agents = @("agents")
)

$ErrorActionPreference = "Stop"
$SkillName = "ai-film-drama-creator"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SrcDir = Join-Path $RepoRoot "skills\$SkillName"

if (-not (Test-Path $SrcDir)) {
    Write-Error "Skill directory not found: $SrcDir"
    exit 1
}

function Install-To {
    param([string]$Dest, [string]$Label)
    $Parent = Split-Path -Parent $Dest
    if (-not (Test-Path $Parent)) { New-Item -ItemType Directory -Path $Parent -Force | Out-Null }
    if (Test-Path $Dest) { Remove-Item -Recurse -Force $Dest }
    Copy-Item -Recurse -Force $SrcDir $Dest
    Write-Host "[OK] Installed for $Label -> $Dest" -ForegroundColor Green
}

function Resolve-Agent {
    param([string]$Agent)
    $HomeDir = $env:USERPROFILE
    if ($Global) {
        switch ($Agent.ToLower()) {
            "agents"      { Install-To "$HomeDir\.agents\skills\$SkillName" "Universal (.agents)" }
            "antigravity" { Install-To "$HomeDir\.gemini\config\skills\$SkillName" "Google Antigravity" }
            "claude"      { Install-To "$HomeDir\.claude\skills\$SkillName" "Claude Code" }
            "cursor"      { Install-To "$HomeDir\.cursor\skills\$SkillName" "Cursor" }
            "windsurf"    { Install-To "$HomeDir\.codeium\windsurf\skills\$SkillName" "Windsurf" }
            "copilot"     { Install-To "$HomeDir\.copilot\skills\$SkillName" "GitHub Copilot" }
            "openclaw"    { Install-To "$HomeDir\.openclaw\skills\$SkillName" "OpenClaw" }
            "cline"       { Install-To "$HomeDir\.cline\skills\$SkillName" "Cline" }
            "all"         { @("agents","antigravity","claude","cursor","windsurf","copilot","openclaw","cline") | ForEach-Object { Resolve-Agent $_ } }
            default       { Write-Error "Unknown agent: $Agent" }
        }
    } else {
        switch ($Agent.ToLower()) {
            "agents"      { Install-To "$Dir\.agents\skills\$SkillName" "Universal (.agents)" }
            "antigravity" { Install-To "$Dir\.agents\skills\$SkillName" "Google Antigravity" }
            "claude"      { Install-To "$Dir\.claude\skills\$SkillName" "Claude Code" }
            "cursor"      { Install-To "$Dir\.cursor\skills\$SkillName" "Cursor" }
            "windsurf"    { Install-To "$Dir\.windsurf\skills\$SkillName" "Windsurf" }
            "copilot"     { Install-To "$Dir\.github\skills\$SkillName" "GitHub Copilot" }
            "openclaw"    { Install-To "$Dir\skills\$SkillName" "OpenClaw" }
            "cline"       { Install-To "$Dir\.cline\skills\$SkillName" "Cline" }
            "all"         { @("agents","claude","cursor","windsurf","copilot","cline") | ForEach-Object { Resolve-Agent $_ } }
            default       { Write-Error "Unknown agent: $Agent" }
        }
    }
}

foreach ($a in $Agents) {
    Resolve-Agent $a
}

Write-Host ""
Write-Host 'Done! Try prompting your agent: "我想做一个古风悬疑反转 AI 漫剧短片"' -ForegroundColor Cyan
