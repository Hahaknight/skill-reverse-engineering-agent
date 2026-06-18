$ErrorActionPreference = "Stop"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$source = Join-Path $scriptDir "claude\skill-reverse-engineering-agent"
$target = Join-Path $HOME ".claude\skills\skill-reverse-engineering-agent"

if (!(Test-Path $source)) {
  throw "Source skill package not found: $source"
}

New-Item -ItemType Directory -Force (Split-Path -Parent $target) | Out-Null
if (Test-Path $target) {
  Remove-Item -Recurse -Force $target
}

Copy-Item -Recurse -Force $source $target

Write-Host "Installed Skill Reverse Engineering Agent for Claude Code:"
Write-Host "  $target"
Write-Host ""
Write-Host "Use it with:"
Write-Host "  /skill-reverse-engineering-agent"
