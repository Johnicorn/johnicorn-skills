# Copies the stafete skills to Claude Code (~/.claude/skills) and Antigravity (~/.agents/skills).
# Usage (PowerShell, from this folder):   .\install.ps1
# Only Antigravity, other folder:         .\install.ps1 -Targets "$HOME\.gemini\config\skills"
# If PowerShell blocks the script:        powershell -ExecutionPolicy Bypass -File .\install.ps1
# ASCII only on purpose: Windows PowerShell 5.1 reads a .ps1 without BOM as ANSI.
param(
    [string[]]$Targets = @(
        (Join-Path $HOME '.claude\skills'),
        (Join-Path $HOME '.agents\skills')
    )
)

$source = Join-Path $PSScriptRoot 'skills'
foreach ($target in $Targets) {
    New-Item -ItemType Directory -Force -Path $target | Out-Null
    Get-ChildItem -Path $source -Directory | ForEach-Object {
        $dest = Join-Path $target $_.Name
        if (Test-Path $dest) { Remove-Item -Recurse -Force -Path $dest }
        Copy-Item -Recurse -Path $_.FullName -Destination $dest
        Write-Host "OK  $($_.Name)  ->  $dest"
    }
}
Write-Host "Done. Start a new session in each tool; the skills show up when you type /"
