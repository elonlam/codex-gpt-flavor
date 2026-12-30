<#
.SYNOPSIS
    Codex . GPT-Flavor installer for Windows (PowerShell 5.1+ / PowerShell 7+).

.DESCRIPTION
    Copies the 16 skills of this repository into %USERPROFILE%\.codex\skills
    and places the AGENTS.md template into %USERPROFILE%\.codex.

    If an AGENTS.md already exists it is NEVER overwritten silently:
      - identical  -> nothing to do
      - different  -> template is written to AGENTS.gpt-flavor.md for manual merge
      - -Force     -> old AGENTS.md is backed up (AGENTS.md.bak-<time>) and replaced

.PARAMETER CodexHome
    Codex home directory. Default: $env:USERPROFILE\.codex

.PARAMETER SkipAgents
    Do not touch AGENTS.md at all; only install skills.

.PARAMETER Force
    Back up an existing AGENTS.md and replace it with the template.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\install.ps1

.EXAMPLE
    pwsh -File .\install.ps1 -Force
#>
[CmdletBinding()]
param(
    [string]$CodexHome = (Join-Path $env:USERPROFILE '.codex'),
    [switch]$SkipAgents,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$skillsSrc = Join-Path $root 'skills'

if (-not (Test-Path (Join-Path $skillsSrc 'modsearch\SKILL.md'))) {
    throw "skills folder not found next to install.ps1 ($skillsSrc). Run this script from the repository root."
}

$skillsDst = Join-Path $CodexHome 'skills'
New-Item -ItemType Directory -Force -Path $skillsDst | Out-Null

# Collect skill folders: skills\* plus skills\third-party\*
$dirs = @()
$dirs += Get-ChildItem -Path $skillsSrc -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }
$thirdParty = Join-Path $skillsSrc 'third-party'
if (Test-Path $thirdParty) {
    $dirs += Get-ChildItem -Path $thirdParty -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }
}

$installed = @()
foreach ($d in $dirs) {
    $target = Join-Path $skillsDst $d.Name
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    Copy-Item -Path (Join-Path $d.FullName '*') -Destination $target -Recurse -Force
    $installed += $d.Name
}

Write-Host ""
Write-Host ("[OK] Installed {0} skills -> {1}" -f $installed.Count, $skillsDst) -ForegroundColor Green
Write-Host ("     " + ($installed -join ', '))

if (-not $SkipAgents) {
    $agentsSrc = Join-Path $root 'AGENTS.md'
    $agentsDst = Join-Path $CodexHome 'AGENTS.md'
    if (-not (Test-Path $agentsDst)) {
        Copy-Item -Path $agentsSrc -Destination $agentsDst -Force
        Write-Host ("[OK] AGENTS.md -> {0}" -f $agentsDst) -ForegroundColor Green
    }
    else {
        $old = [System.IO.File]::ReadAllText($agentsDst)
        $new = [System.IO.File]::ReadAllText($agentsSrc)
        if ($old.Trim() -eq $new.Trim()) {
            Write-Host "[OK] AGENTS.md is already up to date."
        }
        elseif ($Force) {
            $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
            $backup = "$agentsDst.bak-$stamp"
            Copy-Item -Path $agentsDst -Destination $backup -Force
            Copy-Item -Path $agentsSrc -Destination $agentsDst -Force
            Write-Host ("[OK] AGENTS.md replaced (old one backed up to {0})" -f $backup) -ForegroundColor Yellow
        }
        else {
            $alt = Join-Path $CodexHome 'AGENTS.gpt-flavor.md'
            Copy-Item -Path $agentsSrc -Destination $alt -Force
            Write-Host "[!] You already have an AGENTS.md - it was NOT touched." -ForegroundColor Yellow
            Write-Host ("    Template written to {0}; merge the parts you want, or re-run with -Force to back up & replace." -f $alt)
        }
    }
}
else {
    Write-Host "[--] Skipped AGENTS.md (-SkipAgents)."
}

Write-Host ""
Write-Host "Done. Restart Codex to pick up the new skills." -ForegroundColor Cyan
