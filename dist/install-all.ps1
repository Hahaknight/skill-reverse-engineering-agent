$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

& (Join-Path $scriptDir "install-claude.ps1")
Write-Host ""
& (Join-Path $scriptDir "install-hermes.ps1")

Write-Host ""
Write-Host "Installed Skill Reverse Engineering Agent for Claude Code and Hermes."
