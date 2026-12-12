<#
.SYNOPSIS
    Installs agy-cli-setup rules, hooks, and settings into %USERPROFILE%\.gemini.
.PARAMETER DryRun
    Preview file operations without modifying the system.
#>
[CmdletBinding()]
param(
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$repoRoot = $PSScriptRoot
$geminiConfig = Join-Path $env:USERPROFILE ".gemini\config"
$agyDir = Join-Path $env:USERPROFILE ".gemini\antigravity-cli"

$copies = @(
    @{ Src = (Join-Path $repoRoot "config\AGENTS.md"); Dst = (Join-Path $geminiConfig "AGENTS.md") },
    @{ Src = (Join-Path $repoRoot "config\hooks.json"); Dst = (Join-Path $geminiConfig "hooks.json") },
    @{ Src = (Join-Path $repoRoot "config\hooks\safety_gate.py"); Dst = (Join-Path $geminiConfig "hooks\safety_gate.py") }
)

foreach ($item in $copies) {
    $dstDir = Split-Path -Parent $item.Dst
    if ($DryRun) {
        Write-Output "[DryRun] Copy $($item.Src) -> $($item.Dst)"
        continue
    }
    New-Item -ItemType Directory -Path $dstDir -Force | Out-Null
    if (Test-Path $item.Dst) {
        Copy-Item -Path $item.Dst -Destination "$($item.Dst).bak" -Force
    }
    Copy-Item -Path $item.Src -Destination $item.Dst -Force
    Write-Output "Installed $($item.Dst)"
}

Write-Output "Note: Merge agy\settings.json into $agyDir\settings.json and windows-terminal\keybinding.json into your Windows Terminal settings.json."
